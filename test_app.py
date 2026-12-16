from app import divide

def test_divide():
    assert divide(10, 2) == 5

def test_divide_float():
    assert divide(7, 2) == 3.5
