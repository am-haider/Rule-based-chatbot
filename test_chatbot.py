"""Tests for the rule-based chatbot's get_response function.

Run with:  python -m unittest test_chatbot -v
"""

import unittest

from Rule_based_chatbot import get_response


class TestGetResponse(unittest.TestCase):
    def test_greetings(self):
        for message in ["hi", "hello", "hey", "good morning", "good afternoon", "good evening"]:
            with self.subTest(message=message):
                self.assertEqual(get_response(message), "Hello! Nice to meet you.")

    def test_greeting_ignores_case_and_punctuation(self):
        self.assertEqual(get_response("Hello!"), "Hello! Nice to meet you.")

    def test_exit_words_end_the_chat(self):
        for message in ["exit", "bye", "quit", "Bye."]:
            with self.subTest(message=message):
                self.assertIsNone(get_response(message))

    def test_empty_input(self):
        self.assertEqual(
            get_response("   "),
            "Please type something, or 'exit' to end the chat.",
        )

    def test_name_question(self):
        self.assertEqual(
            get_response("what is your name?"), "My name is AI Chatbot."
        )

    def test_who_are_you(self):
        self.assertEqual(
            get_response("who are you?"), "My name is AI Chatbot."
        )
        # A greeting plus the question still answers the question.
        self.assertEqual(
            get_response("hello who are you"), "My name is AI Chatbot."
        )

    def test_how_are_you(self):
        self.assertEqual(
            get_response("how are you"), "I'm doing great! Thanks for asking."
        )

    def test_time_and_date(self):
        self.assertTrue(get_response("what time is it").startswith("Current time is "))
        self.assertTrue(
            get_response("what is the date today").startswith("Today's date is ")
        )

    def test_day_of_week(self):
        self.assertTrue(get_response("what day is it today").startswith("Today is "))
        self.assertTrue(
            get_response("hello what day is it").startswith("Today is ")
        )

    def test_month_and_year(self):
        self.assertTrue(
            get_response("what month is it").startswith("This month is ")
        )
        self.assertTrue(
            get_response("hello what year is it").startswith("This year is ")
        )

    def test_what_is_ai(self):
        self.assertIn("Artificial Intelligence", get_response("what is ai"))

    def test_help_and_thanks(self):
        self.assertIn("I can answer", get_response("help"))
        self.assertEqual(get_response("thank you"), "You're welcome!")

    def test_favourite_colour_both_spellings(self):
        expected = "I like blue because it represents technology."
        self.assertEqual(get_response("what is your favorite color"), expected)
        self.assertEqual(get_response("what is your favourite colour"), expected)

    def test_substrings_do_not_trigger_rules(self):
        # "update" contains "date" and "sometimes" contains "time", but
        # neither message is asking for the date or the time.
        unknown = "Sorry, I don't understand that. Please try another question."
        self.assertEqual(get_response("please update me"), unknown)
        self.assertEqual(get_response("sometimes I code"), unknown)

    def test_greeting_with_extra_words(self):
        self.assertEqual(
            get_response("hello there"), "Hello! Nice to meet you."
        )
        self.assertEqual(
            get_response("good   morning!"), "Hello! Nice to meet you."
        )

    def test_greeting_plus_question_answers_the_question(self):
        self.assertTrue(
            get_response("hello what time is it").startswith("Current time is ")
        )

    def test_more_exit_phrases(self):
        for message in ["goodbye", "see you", "See you later!"]:
            with self.subTest(message=message):
                self.assertIsNone(get_response(message))

    def test_good_night_and_polite_exit_phrases(self):
        self.assertEqual(get_response("good night"), "Good night! Sleep well.")
        self.assertEqual(
            get_response("Good night everyone!"), "Good night! Sleep well."
        )
        for message in ["bye now", "exit please", "quit please"]:
            with self.subTest(message=message):
                self.assertIsNone(get_response(message))

    def test_simple_arithmetic(self):
        self.assertEqual(get_response("what is 12 + 5"), "The answer is 17.")
        self.assertEqual(get_response("7 * 6"), "The answer is 42.")
        self.assertEqual(get_response("calculate 10 / 4"), "The answer is 2.5.")
        self.assertEqual(
            get_response("what is 5 / 0"), "Sorry, I cannot divide by zero."
        )

    def test_percentage_calculation(self):
        self.assertEqual(get_response("what is 20% of 150"), "The answer is 30.")
        self.assertEqual(get_response("calculate 12.5% of 80"), "The answer is 10.")
        self.assertEqual(get_response("50% of 9"), "The answer is 4.5.")

    def test_unit_conversions(self):
        self.assertEqual(
            get_response("convert 10 km to miles"),
            "The answer is 6.21371 miles.",
        )
        self.assertEqual(
            get_response("what is 100 celsius in fahrenheit"),
            "The answer is 212 fahrenheit.",
        )
        self.assertEqual(
            get_response("convert 32 fahrenheit to celsius"),
            "The answer is 0 celsius.",
        )
        self.assertEqual(
            get_response("convert 1 kg to pounds"),
            "The answer is 2.20462 pounds.",
        )
        self.assertEqual(
            get_response("convert 10 km to kg"),
            "Sorry, I cannot convert between those units.",
        )

    def test_powers(self):
        self.assertEqual(get_response("what is 2 ^ 3"), "The answer is 8.")
        self.assertEqual(
            get_response("calculate 5 to the power of 2"), "The answer is 25."
        )
        self.assertEqual(get_response("2 ** 10"), "The answer is 1024.")
        self.assertEqual(get_response("3^2"), "The answer is 9.")
        self.assertEqual(
            get_response("what is -4 ^ 0.5"),
            "Sorry, I cannot work out that power.",
        )
        self.assertEqual(
            get_response("what is 2 ^ 20"),
            "Sorry, that power is too large for me.",
        )
        self.assertEqual(
            get_response("what is 0 ^ -1"), "Sorry, I cannot divide by zero."
        )

    def test_square_roots(self):
        self.assertEqual(
            get_response("what is square root of 144"), "The answer is 12."
        )
        self.assertEqual(get_response("sqrt(81)"), "The answer is 9.")
        self.assertEqual(
            get_response("calculate the square root of 2.25"),
            "The answer is 1.5.",
        )
        self.assertEqual(
            get_response("what is square root of -4"),
            "Sorry, I cannot work out the square root of a negative number.",
        )

    def test_cube_roots(self):
        self.assertEqual(
            get_response("what is cube root of 27"), "The answer is 3."
        )
        self.assertEqual(get_response("cbrt(64)"), "The answer is 4.")
        self.assertEqual(
            get_response("calculate the cube root of -8"),
            "The answer is -2.",
        )
        self.assertEqual(
            get_response("what is cube root of 0"), "The answer is 0."
        )

    def test_factorials(self):
        self.assertEqual(
            get_response("what is factorial of 5"), "The answer is 120."
        )
        self.assertEqual(get_response("factorial of 0"), "The answer is 1.")
        self.assertEqual(
            get_response("calculate the factorial of 6"),
            "The answer is 720.",
        )
        self.assertEqual(
            get_response("what is factorial of -3"),
            "Sorry, factorial needs a whole number that is not negative.",
        )
        self.assertEqual(
            get_response("what is factorial of 2.5"),
            "Sorry, factorial needs a whole number that is not negative.",
        )
        self.assertEqual(
            get_response("what is factorial of 21"),
            "Sorry, that factorial is too large for me.",
        )

    def test_absolute_values(self):
        self.assertEqual(
            get_response("what is absolute value of -5"), "The answer is 5."
        )
        self.assertEqual(get_response("abs(-3.5)"), "The answer is 3.5.")
        self.assertEqual(
            get_response("calculate the absolute value of 7"),
            "The answer is 7.",
        )
        self.assertEqual(
            get_response("what is absolute value of 0"), "The answer is 0."
        )

    def test_rounding(self):
        self.assertEqual(
            get_response("what is 3.567 rounded to 2 decimal places"),
            "The answer is 3.57.",
        )
        self.assertEqual(
            get_response("round 3.567 to 1 decimal place"),
            "The answer is 3.6.",
        )
        # Half-up: 2.5 rounds to 3, not Python round()'s 2.
        self.assertEqual(
            get_response("what is 2.5 rounded to 0 decimal places"),
            "The answer is 3.",
        )
        self.assertEqual(
            get_response("calculate -1.25 rounded to 1 decimal place"),
            "The answer is -1.3.",
        )
        self.assertEqual(
            get_response("what is 3.567 rounded to 7 decimal places"),
            "Sorry, I can round to at most 6 decimal places.",
        )

    def test_unknown_input(self):
        self.assertEqual(
            get_response("tell me a story about dragons"),
            "Sorry, I don't understand that. Please try another question.",
        )


if __name__ == "__main__":
    unittest.main()


