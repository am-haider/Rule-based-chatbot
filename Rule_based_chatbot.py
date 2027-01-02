# Rule-Based AI Chatbot

import math
import re
from decimal import ROUND_HALF_UP, Decimal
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

    # Unit conversions, e.g. "convert 10 km to miles" or
    # "what is 100 celsius in fahrenheit". Strict pattern only.
    conversion = re.fullmatch(
        r"(?:what is |convert )?(-?\d+(?:\.\d+)?) "
        r"(km|kilometres?|kilometers?|miles?|kg|kilograms?|pounds?|lbs?|"
        r"celsius|fahrenheit) (?:to|in) "
        r"(km|kilometres?|kilometers?|miles?|kg|kilograms?|pounds?|lbs?|"
        r"celsius|fahrenheit)",
        user,
    )
    if conversion:
        value_text, source, target = conversion.groups()
        value = float(value_text)
        groups = {
            "distance": {"km", "kilometre", "kilometres", "kilometer",
                         "kilometers", "mile", "miles"},
            "weight": {"kg", "kilogram", "kilograms", "pound", "pounds",
                       "lb", "lbs"},
            "temperature": {"celsius", "fahrenheit"},
        }
        kind = next((name for name, units in groups.items()
                     if source in units and target in units), None)
        if kind is None:
            return "Sorry, I cannot convert between those units."
        if kind == "temperature":
            result = (value * 9 / 5 + 32 if source == "celsius"
                      else (value - 32) * 5 / 9) if source != target else value
        elif kind == "distance":
            km = value if source in groups["distance"] - {"mile", "miles"} else value * 1.609344
            result = km if target in groups["distance"] - {"mile", "miles"} else km / 1.609344
        else:
            kg = value if source in {"kg", "kilogram", "kilograms"} else value * 0.45359237
            result = kg if target in {"kg", "kilogram", "kilograms"} else kg / 0.45359237
        return f"The answer is {result:g} {target}."

    # Absolute values, e.g. "what is absolute value of -5" or "abs(-3.5)".
    absolute = re.fullmatch(
        r"(?:what is |calculate )?(?:the )?(?:absolute value of|abs of|abs) *"
        r"\(?(-?\d+(?:\.\d+)?)\)?",
        user,
    )
    if absolute:
        return f"The answer is {abs(float(absolute.group(1))):g}."

    # Factorials, e.g. "what is factorial of 5". Whole numbers
    # only, capped at 20 so the answer stays readable.
    factorial = re.fullmatch(
        r"(?:what is |calculate )?(?:the )?factorial of (-?\d+(?:\.\d+)?)",
        user,
    )
    if factorial:
        value = float(factorial.group(1))
        if value < 0 or not value.is_integer():
            return "Sorry, factorial needs a whole number that is not negative."
        if value > 20:
            return "Sorry, that factorial is too large for me."
        return f"The answer is {math.factorial(int(value))}."

    # Cube roots, e.g. "what is cube root of 27" or "cbrt(64)".
    # Unlike square roots, cube roots of negative numbers are real.
    cube_root = re.fullmatch(
        r"(?:what is |calculate )?(?:the )?(?:cube root of|cbrt of|cbrt) *"
        r"\(?(-?\d+(?:\.\d+)?)\)?",
        user,
    )
    if cube_root:
        value = float(cube_root.group(1))
        result = abs(value) ** (1 / 3)
        if value < 0:
            result = -result
        return f"The answer is {result:g}."

    # Square roots, e.g. "what is square root of 144" or "sqrt(144)".
    square_root = re.fullmatch(
        r"(?:what is |calculate )?(?:the )?(?:square root of|sqrt of|sqrt) *"
        r"\(?(-?\d+(?:\.\d+)?)\)?",
        user,
    )
    if square_root:
        value = float(square_root.group(1))
        if value < 0:
            return "Sorry, I cannot work out the square root of a negative number."
        return f"The answer is {value ** 0.5:g}."

    # Powers, e.g. "what is 2 ^ 3" or "2 to the power of 3".
    # The exponent is capped so a huge power cannot hang the chat
    # or produce an unreadable answer.
    power = re.fullmatch(
        r"(?:what is |calculate )?(-?\d+(?:\.\d+)?) *"
        r"(?:\^|\*\*|to the power of) *(-?\d+(?:\.\d+)?)",
        user,
    )
    if power:
        base, exponent = (float(value) for value in power.groups())
        if abs(exponent) > 12:
            return "Sorry, that power is too large for me."
        if base == 0 and exponent < 0:
            return "Sorry, I cannot divide by zero."
        if base < 0 and not exponent.is_integer():
            return "Sorry, I cannot work out that power."
        return f"The answer is {base ** exponent:g}."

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

    # Rounding, e.g. "what is 3.567 rounded to 2 decimal places"
    # or "round 3.567 to 1 decimal place". Half-up rounding, so
    # 2.5 rounds to 3 the way most people expect (Python's round()
    # would give 2). Decimal places are capped at 6.
    rounding = re.fullmatch(
        r"(?:what is |calculate )?(-?\d+(?:\.\d+)?) rounded to "
        r"(\d+) decimal places?",
        user,
    ) or re.fullmatch(
        r"round (-?\d+(?:\.\d+)?) to (\d+) decimal places?",
        user,
    )
    if rounding:
        value_text, places_text = rounding.groups()
        places = int(places_text)
        if places > 6:
            return "Sorry, I can round to at most 6 decimal places."
        quantum = Decimal(1).scaleb(-places)
        result = Decimal(value_text).quantize(quantum, rounding=ROUND_HALF_UP)
        return f"The answer is {result:f}."

    if "what is ai" in user:
        return (
            "AI stands for Artificial Intelligence. It enables machines to "
            "perform tasks that usually require human intelligence."
        )

    if _has_word(user, "help"):
        return (
            "I can answer simple questions, greet you, tell the date, "
            "time, day, month and year, do simple sums like "
            "'what is 12 + 5', 'what is 20% of 150' or "
            "'convert 10 km to miles', 'what is 2 ^ 3' or "
            "'what is square root of 144', 'what is cube root of 27' or "
            "'what is factorial of 5', 'what is absolute value of -5' or "
            "'what is 3.567 rounded to 2 decimal places', "
            "and chat with you."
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


