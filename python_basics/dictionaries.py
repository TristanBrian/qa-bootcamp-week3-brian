
# A dictionary stores data as key-value pairs.
user = {
    "name": "Brian",
    "role": "QA Engineer",
    "active": True
}

# Access a value using its key.
print("Name:", user["name"])

# Use get() to safely access a key.
print("Role:", user.get("role"))

# get() returns None when the key does not exist.
print("Email:", user.get("email"))

# Provide a default value when the key is missing.
print("Country:", user.get("country", "Kenya"))
