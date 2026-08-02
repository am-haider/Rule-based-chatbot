# Rule-Based AI Chatbot

print("=" * 50)
print("Welcome to the Rule-Based AI Chatbot!")
print("Type 'exit' or 'bye' to end the chat.")
print("=" * 50)

while True:
    user = input("\nYou: ").strip().lower()

    # Exit
    if user in ["exit", "bye", "quit"]:
        print("Bot: Goodbye! Have a great day!")
        break

    # Greetings
    elif user in ["hi", "hello", "hey", "good morning", "good evening"]:
        print("Bot: Hello! Nice to meet you.")

    # Asking name
    elif "your name" in user:
        print("Bot: My name is AI Chatbot.")

    # Asking about chatbot
    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking.")

    # Asking time
    elif "time" in user:
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        print("Bot: Current time is", current_time)

    # Asking date
    elif "date" in user:
        from datetime import datetime
        current_date = datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's date is", current_date)

    # Asking about AI
    elif "what is ai" in user:
        print("Bot: AI stands for Artificial Intelligence. It enables machines to perform tasks that usually require human intelligence.")

    # Asking help
    elif "help" in user:
        print("Bot: I can answer simple questions, greet you, tell the date and time, and chat with you.")

    # Thank you
    elif "thank" in user:
        print("Bot: You're welcome!")

    # Favourite colour
    elif "favorite color" in user or "favourite colour" in user:
        print("Bot: I like blue because it represents technology.")

    # Default response
    else:
        print("Bot: Sorry, I don't understand that. Please try another question.")