'''
Camel to Snake
Given a string in camel case, return the snake case version of the string using the following rules:

The input string will contain only letters (A-Z and a-z) and will always start with a lowercase letter.
Every uppercase letter in the camel case string starts a new word.
Convert all letters to lowercase.
Separate words with an underscore (_).
Tests:
Waiting:1. to_snake("helloWorld") should return "hello_world".
Waiting:2. to_snake("myVariableName") should return "my_variable_name".
Waiting:3. to_snake("freecodecampDailyChallenges") should return "freecodecamp_daily_challenges".
'''
import pytest

def camelToSnake(text):
    result = "".join(f"_{char.lower()}" if char.isupper() else char for char in text)
    return result

@pytest.mark.parametrize(
    "input_text,expected",
    [
        ("helloWorld","hello_world"),
        ("myVariableName","my_variable_name"),
        ("freecodecampDailyChallenges","freecodecamp_daily_challenges"),
        ("word","word"),
        ("",""),
    ],
)

def test_camelToSnake(input_text, expected):
    assert camelToSnake(input_text) == expected