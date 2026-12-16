import pytest
from app import divide, check

def test_divide():
    assert divide(10, 2) == 5

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

def test_check_one():
    assert check(1) == "one"

def test_check_other():
    assert check(2) == "other"
