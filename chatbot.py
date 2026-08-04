import random
from datetime import datetime

print("=" * 50)
print(" Welcome to the Chatbot")
print("Type 'bye' to end the conversation.")
print("=" * 50)

greetings = [
    "Hello!",
    "Hi there!",
    "Hey! Nice to meet you.",
    "Hello! How can I help you today?"
]

while True:
    user = input("\nYou: ").strip().lower()

    # Exit
    if user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a wonderful day.")
        break

    # Greetings
    elif any(word in user for word in ["hello", "hi", "hey"]):
        print("Bot:", random.choice(greetings))

    # Name
    elif "name" in user:
        print("Bot: My name is Chatbot. I am a simple chatbot.")

    # How are you
    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking.")

    # Time
    elif "time" in user:
        current_time = datetime.now().strftime("%I:%M %p")
        print(f"Bot: The current time is {current_time}")

    # Date
    elif "date" in user:
        current_date = datetime.now().strftime("%d-%m-%Y")
        print(f"Bot: Today's date is {current_date}")

    # AI
    elif "ai" in user or "artificial intelligence" in user:
        print("Bot: AI stands for Artificial Intelligence. It enables machines to perform tasks that normally require human intelligence.")

    # Python
    elif "python" in user:
        print("Bot: Python is a popular programming language used in AI, web development, automation, and data science.")

    # Help
    elif "help" in user:
        print("""
Bot: I can answer questions about:
- Greetings
- My name
- Time
- Date
- AI
- Python
- Your favourite color
- Thank you messages
- Bye
""")

    # Favourite color
    elif "color" in user or "colour" in user:
        print("Bot: I like blue because it represents technology.")

    # Thank you
    elif "thank" in user:
        print("Bot: You're welcome! ")

    # Who created you
    elif "who created you" in user:
        print("Bot: I was created using Python as a chatbot for codesoft project.")

    # Weather
    elif "weather" in user:
        print("Bot: Sorry, I cannot access live weather information.")

    # Age
    elif "age" in user:
        print("Bot: I don't have an age like humans.")

    # Default response
    else:
        print("Bot: Sorry, I didn't understand that. Type 'help' to see what I can do.")