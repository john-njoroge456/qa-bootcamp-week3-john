# Case 1: notifications switched on
user_with_notifications_on = {
    "id": 1,
    "username": "John_Doe",
    "settings": {"notifications": True}
}
# Case 2: no settings at all
user_with_no_settings = {
    "id": 2,
    "username": "John"
}
# Case 3: settings, but no notifications inside it
user_with_empty_settings = {
    "id": 3,
    "username": "Jane_Doe",
    "settings": {}
}
# Case 4: notifications switched off on purpose
user_opted_out = {
    "id": 4,
    "username": "Opted_Out",
    "settings": {"notifications": False}
}


def is_notified(user: dict) -> bool:
    settings = user.get("settings") or {}
    return settings.get("notifications", False)


users = [
    user_with_notifications_on,
    user_with_no_settings,
    user_with_empty_settings,
    user_opted_out,
]

for user in users:
    print(f"{user['username']}: {is_notified(user)}")
