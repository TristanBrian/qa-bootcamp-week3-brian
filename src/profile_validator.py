
# Profile validator: safely handle optional API response fields

# User profiles are represented using dictionaries.

user_one = {
    "id": 1,
    "username": "Brian",
    "settings": {
        "notifications": True
    }
}

user_two = {
    "id": 2,
    "username": "Alex"
}

user_three = {
    "id": 3,
    "username": "Jordan",
    "settings": {}
}


# Safely check whether a user has notifications enabled.
def is_notified(user):
    settings = user.get("settings") or {}
    return settings.get("notifications", False)


# Test the function with all three users.
print(user_one["username"], is_notified(user_one))
print(user_two["username"], is_notified(user_two))
print(user_three["username"], is_notified(user_three))
