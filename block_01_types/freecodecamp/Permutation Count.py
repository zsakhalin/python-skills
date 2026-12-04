"""
Permutation Count
Given a string, return the number of distinct permutations that can be formed from its characters.

A permutation is any reordering of the characters in the string.
Do not count duplicate permutations.
If the string contains repeated characters, repeated arrangements should only be counted once.
The string will contain only letters (A-Z, a-z).
For example, given "abb", return 3 because there's three unique ways to arrange the letters:
"abb", "bab", and "bba".

Tests:
Waiting:1. count_permutations("abb") should return 3.
Waiting:2. count_permutations("abc") should return 6.
Waiting:3. count_permutations("racecar") should return 630.
Waiting:4. count_permutations("freecodecamp") should return 39916800.
"""

import pytest

def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def count_permutations(s):
    counts = {} # empty dict
    for char in s:
        counts[char] = counts.get(char, 0) + 1 # add and count next char in s

    result = factorial(len(s))
    for char in counts:
        result //= factorial(counts[char])

    return result

print(count_permutations("abb"))

@pytest.mark.parametrize(
    's,k',
    [
        ('abb', 3),
        ('abc', 6),
        ('racecar', 630),
        ('freecodecamp', 39916800),
    ]
)
def test_count_permutations(s, k):
    assert count_permutations(s) == k