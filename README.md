# Rule-Based AI Chatbot

A small command-line chatbot that answers with fixed rules — no machine
learning, no API keys, no dependencies beyond the Python standard library.

## What it does

The bot matches what you type against a set of rules and replies
accordingly:

- **Greetings** — `hi`, `hello`, `hey`, `good morning`, `good evening`
- **Its name** — ask "what is your name"
- **Small talk** — "how are you", "thank you"
- **Time and date** — ask for the current time or today's date
- **About AI** — ask "what is ai"
- **Favourite colour** — ask about its favourite colour
- **Help** — type `help` to see what it can do

Anything it does not recognise gets a polite "I don't understand" reply
and a nudge to try another question.

Type `exit`, `bye` or `quit` to end the chat.

## How to run

```bash
python Rule_based_chatbot.py
```

Requires Python 3 only — there is nothing to install.

## Example

```
==================================================
Welcome to the Rule-Based AI Chatbot!
Type 'exit' or 'bye' to end the chat.
==================================================

You: hello
Bot: Hello! Nice to meet you.

You: what time is it
Bot: Current time is 09:41 AM

You: bye
Bot: Goodbye! Have a great day!
```

## How it works

`Rule_based_chatbot.py` runs a loop: it reads a line, lowercases it, and
checks it against `if/elif` rules in order — exact matches for greetings
and exits, keyword matches (`"time" in user`, `"your name" in user`) for
the rest. The time and date answers use `datetime.now()`, so they are
always current.
