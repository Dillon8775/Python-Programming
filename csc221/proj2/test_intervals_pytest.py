import pytest
from interval import in_interval

@pytest.mark.parametrize("number, start, end, expected", [
    (5, 1, 10, True),    # Inside interval
    (1, 1, 10, True),    # At start boundary
    (10, 1, 10, True),   # At end boundary
    (0, 1, 10, False),   # Below interval
    (11, 1, 10, False),  # Above interval
    (5, 5, 5, True),     # Single-number interval
    (0, -5, 5, True),    # Negative interval
    (-10, -5, 5, False), # Below negative interval
])

def test_in_interval(number, start, end, expected):
    assert in_interval(number, start, end) == expected