import os
from dotenv import load_dotenv
from discord import Intents, Client, Message
from Responses import get_response
from keep_alive import keep_alive

keep_alive()
load_dotenv()
TOKEN = os.environ['Token'] 


intents = Intents.default()
intents.members = True
intents.message_content = True
client = Client(intents=intents)


async def send_message(message: Message, user_message: str) -> None:
    if not user_message:
        print('(Message was empty; check intents)')
        return

    is_private = user_message.startswith('?')
    if is_private:
        user_message = user_message[1:]

    try:
        response = get_response(user_message)
        if is_private:
            await message.author.send(response)
        else:
            await message.channel.send(response)
    except Exception as e:
        print(e)


@client.event
async def on_ready():
    print(f'{client.user} has connected to Discord!')
    for guild in client.guilds:
        if guild.name == "AI Master ChatBot":
            print(f"Connected to '{guild.name}' server (id:{guild.id})")
            print(f"There are {guild.member_count} members")
            print("Guild Members:")
            for member in guild.members:
                print(f" - {member.name}#{member.discriminator}")


@client.event
async def on_message(message: Message):
    if message.author == client.user:
        return

    username = str(message.author)
    user_message = message.content.lower()
    channel = str(message.channel)

    print(f'[{channel}] {username}: "{user_message}"')
    await send_message(message, user_message)


if __name__ == '__main__':
    client.run(TOKEN)
