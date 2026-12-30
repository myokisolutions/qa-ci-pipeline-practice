from calculator import add_numbers
from calculator import subtract_numbers
from calculator import multiply_numbers


def test_add_numbers():
    assert add_numbers(5, 3) == 8


def test_subtract_numbers():
    assert subtract_numbers(10, 4) == 6


def test_multiply_numbers():
    assert multiply_numbers(3, 4) == 12
