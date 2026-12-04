import pytest


# Test a simple calculation
def test_addition():
    result = 2 + 3
    assert result == 5


# Test string equality
def test_greeting():
    greeting = "Hello, Brian!"
    assert greeting == "Hello, Brian!"


# Test multiple assertions
def test_user_details():
    user = {
        "name": "Brian",
        "active": True,
        "role": "QA Engineer"
    }

    assert user["name"] == "Brian"
    assert user["active"] is True
    assert user["role"] == "QA Engineer"


# Parameterized test
@pytest.mark.parametrize(
    "number, expected",
    [
        (2, 4),
        (3, 9),
        (4, 16),
        (5, 25)
    ]
)
def test_square(number, expected):
    assert number ** 2 == expected
