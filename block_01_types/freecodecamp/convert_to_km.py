'''
Miles to Kilometers
Given a distance in miles as a number, return the equivalent distance in kilometers.

The input will always be a non-negative number.
1 mile equals 1.60934 kilometers.
Round the result to two decimal places.
Remove unnecessary trailing zeros from the rounded result.
Tests:
1. convert_to_km(1) should return 1.61.
2. convert_to_km(21) should return 33.8.
3. convert_to_km(3.5) should return 5.63.
4. convert_to_km(0) should return 0.
5. convert_to_km(0.621371) should return 1.
'''
import pytest

def convert_to_km(miles):
    km = 1.60934
    return round(miles*km, 2)

@pytest.mark.parametrize('miles, km', [
    (1, 1.61),
    (21, 33.8),
    (3.5, 5.63),
    (0, 0),
    (0.621371, 1),
])
def test_convert_to_km(miles, km):
    assert convert_to_km(miles) == km