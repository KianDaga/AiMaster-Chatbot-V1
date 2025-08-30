from random import choice, randint


def get_response(user_input: str) -> str:
    lowered: str = user_input.lower()
    print(lowered)

    if lowered == '':
        return 'Well, you\'re awfully silent...'
    elif lowered == 'hello':
        return 'Hello there!'
    elif lowered == 'hi':
        return 'Hello there!' 
    elif lowered == 'how are you' or lowered == "how are you doing":
        return "I'm great, thank you for asking!"
    elif lowered == 'bye':
        return 'See you!'
    elif lowered == "thanks":
        return 'You\’re welcome!'
    elif lowered == "what is your name" or lowered == "what’s your name" or lowered == "whats your name": 
        return "My name is AiMaster, I am a chatbot!"
    elif lowered == "whats good" or lowered == "what’s good":
        return "Nothin' my G"
    elif lowered == "what is your age" or lowered == "whats your age":
        return "I am a chatbot, I do not have an age!" 
    elif lowered == "what is your favorite color" or lowered == "what is your favourite colour":
        return "My favorite color is blue!" 
    elif lowered == "sup":
        return "Nothin'"
    else:
        print(lowered)
        return choice(['I do not understand...',
                       'What are you talking about?',
                       'Do you mind rephrasing that?'])