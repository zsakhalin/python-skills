'''
Markdown Ordered List Item Converter
Given a string representing an ordered list item in Markdown, return the equivalent HTML string.

A valid ordered list item in Markdown must:

Start with zero or more spaces, followed by
A number (1 or greater) and a period (.), followed by
At least one space, and then
The list item text.
If the string doesn't have the exact format above, return "Invalid format". Otherwise, wrap the list item text in li tags and return the string.

For example, given "1. My item", return "<li>My item</li>".

Note: The console may not display HTML tags in strings when logging messages. Check the browser console to see logs with tags included.

Tests:
Waiting:1. convert_list_item("1. My item") should return "<li>My item</li>".
Waiting:2. convert_list_item(" 1.  Another item") should return "<li>Another item</li>".
Waiting:3. convert_list_item("1 . invalid item") should return "Invalid format".
Waiting:4. convert_list_item("2. list item text") should return "<li>list item text</li>".
Waiting:5. convert_list_item(". invalid again") should return "Invalid format".
Waiting:6. convert_list_item("A. last invalid") should return "Invalid format".
'''
import re

import pytest

def convert_list_item(markdown):
    pattern = r"^ *[1-9]\d*\. +(\S.+)$"
    match = re.match(pattern, markdown)
    if match:
        return f"<li>{match.group(1)}</li>"
    return "Invalid format"

@pytest.mark.parametrize(
    "markdown, expected",
    [
        ("1. My item", "<li>My item</li>"),
        (" 1.  Another item", "<li>Another item</li>"),
        ("1 . invalid item", "Invalid format"),
        ("2. list item text", "<li>list item text</li>"),
        (". invalid again", "Invalid format"),
        ("A. last invalid", "Invalid format"),
        ("", "Invalid format"),
        ("0. zero invalid", "Invalid format"),
        ("1.   ", "Invalid format"),
        ("10. Two digits", "<li>Two digits</li>"),
    ]
)
def test_convert_list_item(markdown, expected):
    assert convert_list_item(markdown) == expected