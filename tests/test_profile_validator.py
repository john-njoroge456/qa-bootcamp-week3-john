import pytest

from profile_validator import is_notified


@pytest.mark.parametrize("user, expected", [
    ({"id": 1, "username": "John_Doe", "settings": {"notifications": True}}, True),
    ({"id": 2, "username": "John"}, False),
    ({"id": 3, "username": "Jane_Doe", "settings": {}}, False),
    ({"id": 4, "username": "Opted_Out", "settings": {"notifications": False}}, False),
    ({"id": 5, "username": "No_Value", "settings": None}, False),
], ids=[
    "notifications_on",
    "no_settings",
    "settings_without_notifications",
    "opted_out",
    "settings_none",
])
def test_is_notified(user, expected):
    assert is_notified(user) is expected
