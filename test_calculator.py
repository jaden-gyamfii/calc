from Calculator import add, subtract, multiply, divide, CircleArea
from batch_calculator import process_calculation
def test_add():
    assert add(2, 3) == 5
def test_divide():
    assert divide(6, 2) == 3
def test_multiply():
    assert multiply(2, 3) == 6
def test_subtract():
    assert subtract(6, 2) == 4
def test_circleArea():
    assert CircleArea(-4) == "Error"

def test_divide_uneven():
    # Arrange
    a, b = 5, 2
    # Act
    result = divide(a, b)
    # Assert
    assert result == 2.5

def test_unknown():

    result = process_calculation("Test", "2", "3")
    assert result == ("error", None, "UNKNOWN_OPERATION")
