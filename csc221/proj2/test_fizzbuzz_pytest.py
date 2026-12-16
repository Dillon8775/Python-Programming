import pytest
from fizzbuzz_unittest import fizzbuzz

@pytest.mark.parametrize("number, expected", [
    (3, "fizz"),
    (9, "fizz"),
    (5, "buzz"),
    (10, "buzz"),
    (15, "fizz buzz"),
    (30, "fizz buzz"),
    (1, 1),
    (7, 7),
])
def test_fizzbuzz(number, expected):
    assert fizzbuzz(number) == expected