import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {
                "id": 1,
                "username": "Brian",
                "settings": {"notifications": True}
            },
            True
        ),
        (
            {
                "id": 2,
                "username": "Alex"
            },
            False
        ),
        (
            {
                "id": 3,
                "username": "Jordan",
                "settings": {}
            },
            False
        ),
        (
            {
                "id": 4,
                "username": "Sam",
                "settings": None
            },
            False
        )
    ]
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected