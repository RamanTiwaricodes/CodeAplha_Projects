"""
CodeAlpha - Task 4: Basic Rule-Based Chatbot
"""

import random

RESPONSES = {
    "hello": ["Hi!", "Hello there!", "Hey! Nice to see you."],
    "hi": ["Hi!", "Hello there!", "Hey! Nice to see you."],
    "how are you": ["I'm fine, thanks!", "Doing great, how about you?"],
    "what is your name": ["I'm CodeAlpha Bot!", "You can call me CodeBot."],
    "who created you": ["I was created as a CodeAlpha internship project!"],
    "help": ["I can chat about simple things. Try saying hello, how are you, or bye."],
    "bye": ["Goodbye!", "See you later!", "Bye! Take care."],
}

DEFAULT_RESPONSES = [
    "I'm not sure I understand. Can you rephrase?",
    "Sorry, I didn't get that. Try 'help' to see what I can do.",
    "Hmm, I don't know how to respond to that yet.",
]

EXIT_KEYWORDS = {"bye", "goodbye", "exit", "quit"}


def get_response(user_input):
    text = user_input.strip().lower()

    for keyword, replies in RESPONSES.items():
        if keyword in text:
            return random.choice(replies)

    return random.choice(DEFAULT_RESPONSES)


def chat():
    print("=" * 40)
    print("CodeAlpha Chatbot - type 'bye' to exit")
    print("=" * 40)

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input.lower() in EXIT_KEYWORDS:
            print("Bot:", random.choice(RESPONSES["bye"]))
            break

        response = get_response(user_input)
        print("Bot:", response)


if __name__ == "__main__":
    chat()
