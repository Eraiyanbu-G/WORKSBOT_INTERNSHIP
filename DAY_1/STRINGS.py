username = input("Enter your username: ")

if len(username) < 5:
    print("Username is too short")

elif len(username) > 15:
    print("Username is too long")

elif not username[0].isalpha():
    print("Username must start with a letter")

elif not username.replace("_", "").isalnum():
    print("Username can contain only letters, numbers and underscores")

else:
    print("Valid username")

# Problem 6: Password Strength Checker
# Task: Create a Python program that checks the strength of a password.

# Requirements:
# 1. Password must contain at least 8 characters.
# 2. Must contain at least one uppercase letter.
# 3. Must contain at least one lowercase letter.
# 4. Must contain at least one digit.
# 5. Must contain at least one special character.

password = input("Enter your password: ")

has_upper = False
has_lower = False
has_digit = False
has_special = False

for ch in password:
    if ch.isupper():
        has_upper = True

    elif ch.islower():
        has_lower = True

    elif ch.isdigit():
        has_digit = True

    else:
        has_special = True

if len(password) < 8:
    print("Weak Password: Minimum 8 characters required")

elif has_upper and has_lower and has_digit and has_special:
    print("Strong Password")

else:
    print("Moderate Password: Password requirements not satisfied")