# Example Conversations

A few things the chatbot understands, with the kind of reply to expect.
Wording for time, date, day, month and year replies uses the current
moment, so those answers change whenever you ask.

## Greetings

```text
You: hello
Bot: Hello! Nice to meet you.

You: good afternoon
Bot: Hello! Nice to meet you.

You: good night
Bot: Good night! Sleep well.
```

A greeting followed by a question answers the question instead:

```text
You: hello, what day is it?
Bot: Today is Thursday
```

## Questions about the bot

```text
You: what is your name?
Bot: My name is AI Chatbot.

You: who are you?
Bot: My name is AI Chatbot.

You: how are you?
Bot: I'm doing great! Thanks for asking.

You: what is AI?
Bot: AI stands for Artificial Intelligence. It enables machines to
     perform tasks that usually require human intelligence.
```

## Date and time

```text
You: what time is it?
Bot: Current time is 09:41 AM

You: what is the date today?
Bot: Today's date is 24-12-2026

You: what month is it?
Bot: This month is December

You: what year is it?
Bot: This year is 2026
```

## Simple sums

Two numbers and one operator (`+`, `-`, `*`, `x` or `/`):

```text
You: what is 12 + 5?
Bot: The answer is 17.

You: 7 * 6
Bot: The answer is 42.

You: what is 10 / 0?
Bot: Sorry, I cannot divide by zero.
```

## Percentages, conversions, powers, roots, factorials, absolute values and rounding

```text
You: what is 20% of 150?
Bot: The answer is 30.

You: convert 10 km to miles
Bot: The answer is 6.21371 miles.

You: what is 100 celsius in fahrenheit?
Bot: The answer is 212 fahrenheit.

You: convert 1 kg to pounds
Bot: The answer is 2.20462 pounds.

You: what is 2 ^ 3?
Bot: The answer is 8.

You: what is square root of 144?
Bot: The answer is 12.

You: sqrt(81)
Bot: The answer is 9.

You: what is cube root of 27?
Bot: The answer is 3.

You: cbrt(64)
Bot: The answer is 4.

You: what is factorial of 5?
Bot: The answer is 120.

You: factorial of 0
Bot: The answer is 1.

You: what is absolute value of -5?
Bot: The answer is 5.

You: abs(-3.5)
Bot: The answer is 3.5.

You: what is 3.567 rounded to 2 decimal places?
Bot: The answer is 3.57.

You: round 2.5 to 0 decimal places
Bot: The answer is 3.
```

Conversions cover kilometres/miles, kilograms/pounds and
Celsius/Fahrenheit. Powers use `^`, `**` or "to the power of", with
the exponent capped at 12 so answers stay readable. Square roots use
"square root of" or `sqrt(...)`; negative numbers have no real square
root, so the bot says so instead of guessing. Cube roots use
"cube root of" or `cbrt(...)`, and negative numbers are fine there:
the cube root of -8 is -2. Factorials use "factorial of" with a
whole number from 0 to 20; negative or decimal inputs are rejected.
Absolute values use "absolute value of" or `abs(...)` and drop the
minus sign, so the absolute value of -5 is 5. Rounding uses
"rounded to N decimal places" or "round ... to N decimal places"
(up to 6 places) and rounds half up, so 2.5 rounds to 3.

## Ending the chat

Any of `exit`, `bye`, `quit`, `goodbye`, `see you`, `bye now`,
`exit please` or `quit please` ends the conversation:

```text
You: bye
Bot: Goodbye! Have a great day!
```

Type `help` at any point for a short summary of what the bot can do.
Anything it does not recognise gets a polite "Sorry, I don't understand
that" reply — try rephrasing using the examples above.
