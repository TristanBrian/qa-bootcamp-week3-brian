
# Define a function that greets a user.
def greet_user(name):
    return f"Hello, {name}!"


# Define a function that calculates a total.
def calculate_total(price, quantity):
    return price * quantity


# Call the functions.
message = greet_user("Brian")
total = calculate_total(250, 3)

print(message)
print("Total:", total)
