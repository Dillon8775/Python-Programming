import pytest
from interval import is_prime

@pytest.mark.parametrize("number, expected", [
    (2, True),
    (3, True),
    (5, True),
    (7, True),
    (11, True),
    (13, True),
    (1, False),
    (0, False),
    (-5, False),
    (4, False),
    (6, False),
    (9, False),
    (15, False),
    (100, False),
])

def test_is_prime(number, expected):
    assert is_prime(number) == expected