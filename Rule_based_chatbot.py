# Rule-Based AI Chatbot

import re
from datetime import datetime

EXIT_WORDS = {
    "exit",
    "bye",
    "quit",
    "goodbye",
    "see you",
    "see you later",
    "bye now",
    "exit please",
    "quit please",
}
GREETINGS = {
    "hi",
    "hello",
    "hey",
    "good morning",
    "good afternoon",
    "good evening",
    "good night",
}


def _has_word(text, *words):
    """True if any of `words` appears as a whole word in `text`.

    Whole-word matching stops false triggers such as "update" matching
    "date" or "sometimes" matching "time".
    """
    return any(re.search(rf"\b{re.escape(word)}\b", text) for word in words)


def get_response(user):
    """Return the bot's reply for one user message, or None to end the chat."""
    # Normalise spacing and trailing punctuation so "Hello ,"
    # and "good   morning!" match the same rules as "hello".
    user = " ".join(user.strip().lower().split()).strip("!.?,;:")

    if user in EXIT_WORDS:
        return None

    if not user:
        return "Please type something, or 'exit' to end the chat."

    if user in GREETINGS or any(
        user.startswith(greeting + " ") for greeting in GREETINGS
    ):
        # Also covers "hello there" and "good morning everyone".
        # A greeting followed by a question (e.g. "hello what time
        # is it") falls through so the question rule answers it.
        if not (
            _has_word(user, "time", "date", "day", "month", "year")
            or "your name" in user
            or "who are you" in user
            or "how are you" in user
        ):
            if user.startswith("good night"):
                return "Good night! Sleep well."
            return "Hello! Nice to meet you."

    if "your name" in user or "who are you" in user:
        return "My name is AI Chatbot."

    if "how are you" in user:
        return "I'm doing great! Thanks for asking."

    if _has_word(user, "time"):
        return "Current time is " + datetime.now().strftime("%I:%M %p")

    if _has_word(user, "date"):
        return "Today's date is " + datetime.now().strftime("%d-%m-%Y")

    if "what day" in user or "which day" in user:
        return "Today is " + datetime.now().strftime("%A")

    if "what month" in user or "which month" in user:
        return "This month is " + datetime.now().strftime("%B")

    if "what year" in user or "which year" in user:
        return "This year is " + datetime.now().strftime("%Y")

    # Percentage of a number, e.g. "what is 20% of 150".
    percentage = re.fullmatch(
        r"(?:what is |calculate )?(-?\d+(?:\.\d+)?)% of (-?\d+(?:\.\d+)?)",
        user,
    )
    if percentage:
        percent, total = (float(value) for value in percentage.groups())
        return f"The answer is {percent / 100 * total:g}."

    # Simple arithmetic, e.g. "what is 12 + 5" or "7 * 6".
    # Parsed with a strict pattern, never eval(), so only two
    # numbers and one operator can reach the calculation.
    arithmetic = re.fullmatch(
        r"(?:what is |calculate )?(-?\d+(?:\.\d+)?) *([+\-*/x]) *(-?\d+(?:\.\d+)?)",
        user,
    )
    if arithmetic:
        left, operator, right = arithmetic.groups()
        left, right = float(left), float(right)
        if operator in ("/",) and right == 0:
            return "Sorry, I cannot divide by zero."
        result = {
            "+": left + right,
            "-": left - right,
            "*": left * right,
            "x": left * right,
            "/": left / right,
        }[operator]
        # Show whole numbers without a trailing ".0".
        return f"The answer is {result:g}."

    if "what is ai" in user:
        return (
            "AI stands for Artificial Intelligence. It enables machines to "
            "perform tasks that usually require human intelligence."
        )

    if _has_word(user, "help"):
        return (
            "I can answer simple questions, greet you, tell the date, "
            "time, day, month and year, do simple sums like "
            "'what is 12 + 5' or 'what is 20% of 150', and chat with you."
        )

    if _has_word(user, "thank", "thanks"):
        return "You're welcome!"

    if "favorite color" in user or "favourite colour" in user:
        return "I like blue because it represents technology."

    return "Sorry, I don't understand that. Please try another question."


def main():
    print("=" * 50)
    print("Welcome to the Rule-Based AI Chatbot!")
    print("Type 'exit' or 'bye' to end the chat.")
    print("=" * 50)

    while True:
        try:
            user = input("\nYou: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye! Have a great day!")
            break

        response = get_response(user)
        if response is None:
            print("Bot: Goodbye! Have a great day!")
            break
        print("Bot:", response)


if __name__ == "__main__":
    main()


