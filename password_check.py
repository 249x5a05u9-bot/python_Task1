import re

def check_password_strength(password):
    strength = 0

    # Conditions
    if len(password) >= 8:
        strength += 1

    if re.search(r"[A-Z]", password):
        strength += 1

    if re.search(r"[a-z]", password):
        strength += 1

    if re.search(r"[0-9]", password):
        strength += 1

    if re.search(r"[@$!%*?&]", password):
        strength += 1

    # Display strength
    if strength <= 2:
        return "Weak Password"
    elif strength <= 4:
        return "Medium Password"
    else:
        return "Strong Password"


# Main Program
password = input("Enter your password: ")

result = check_password_strength(password)

print("Password Strength:", result)


''' 
 output:-

Enter your password: hjghvg
Password Strength: Weak Password

Enter your password: tye56468
Password Strength: Medium Password

Enter your password: Akhkl@156
Password Strength: Strong Password

'''