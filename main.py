from datetime import datetime
import random

print("=" * 50)
print("      Smart Rule-Based AI Chatbot")
print("Type 'help' to see available commands")
print("Type 'exit' to quit")
print("=" * 50)

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the computer cold? It forgot to close Windows.",
    "Why do Python developers wear glasses? Because they can't C."
]

while True:

    user_input = input("\nYou: ").strip().lower()

    # Exit
    if user_input == "exit":
        print("Bot: Goodbye! Have a great day.")
        break

    # Greetings
    elif user_input in ["hello", "hi", "hey", "good morning", "good evening"]:
        print("Bot: Hello! How can I help you today?")

    # About Bot
    elif user_input in ["who are you", "what is your name"]:
        print("Bot: I am a Smart Rule-Based AI Chatbot.")

    # Time
    elif user_input == "time":
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"Bot: Current time is {current_time}")

    # Date
    elif user_input == "date":
        current_date = datetime.now().strftime("%d-%m-%Y")
        print(f"Bot: Today's date is {current_date}")

    # Joke
    elif user_input == "joke":
        print("Bot:", random.choice(jokes))

    # Calculator
    elif user_input.startswith("calculate "):
        try:
            expression = user_input.replace("calculate ", "")
            result = eval(expression)
            print(f"Bot: Answer = {result}")
        except:
            print("Bot: Invalid calculation.")

    # Help Menu
    elif user_input == "help":
        print("""
Available Commands:
-------------------
hello / hi / hey
time
date
joke
who are you
what is your name
calculate 10+20
exit
        """)

    # Thanks
    elif user_input in ["thanks", "thank you"]:
        print("Bot: You're welcome!")

    # Fallback
    else:
        print("Bot: Sorry, I don't understand that command.")