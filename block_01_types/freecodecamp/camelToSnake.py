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