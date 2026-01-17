# AiMaster Chatbot V1

A simple Discord bot that replies to questions with predefined responses. Perfect for automating common questions and interactions on your Discord server.

## Features

- 🤖 Automated responses to user questions
- 📝 Customizable responses via `Responses.py`
- 🌐 Can be hosted on Replit for free 24/7 operation
- ⚡ Easy to set up and configure

## Prerequisites

- Python 3.8 or higher
- A Discord Bot Token ([Get one here](https://discord.com/developers/applications))
- Discord.py library

## Installation

1. Clone this repository:
```bash
git clone https://github.com/KianDaga/AiMaster-Chatbot-V1.git
cd AiMaster-Chatbot-V1
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```
or if using Poetry:
```bash
poetry install
```

3. Set up your Discord bot token:
   - Create a `.env` file in the project root
   - Add your token: `DISCORD_TOKEN=your_token_here`

## Configuration

### Adding Custom Responses

Edit the `Responses.py` file to add or modify bot responses. You can customize how the bot responds to different messages and questions.

### Files Structure

- `main.py` - Main bot script and event handlers
- `Responses.py` - Contains all response logic and custom answers
- `keep_alive.py` - Helper script for keeping the bot running on Replit
- `pyproject.toml` - Poetry dependency management

## Usage

### Running Locally

```bash
python main.py
```

### Hosting on Replit

1. Import this repository to Replit
2. Add your Discord token to Replit Secrets as `DISCORD_TOKEN`
3. Click the "Run" button
4. Your bot will be online 24/7!

[View on Replit](https://www.replit.com/@KianDaga1/AiMaster-Chatbot-V1)

## Inviting the Bot to Your Server

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications)
2. Select your application
3. Go to the "OAuth2" tab
4. Under "Scopes", select "bot"
5. Under "Bot Permissions", select the permissions your bot needs
6. Copy the generated URL and open it in your browser
7. Select the server you want to add the bot to

## Contributing

Contributions are welcome! Feel free to:
- Fork the repository
- Create a feature branch
- Submit a pull request

## Support

If you encounter any issues or have questions, please open an issue on GitHub.

## License

This project is open source and available for anyone to use and modify.

---

Made with ❤️ by [KianDaga](https://github.com/KianDaga)