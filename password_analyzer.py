# password_analyzer.py
# This file analyzes password strength

import string

password = input("Enter password to analyze: ")

score = 0

# Length check
if len(password) >= 8:
    score += 1

# Uppercase check
if any(char.isupper() for char in password):
    score += 1

# Lowercase check
if any(char.islower() for char in password):
    score += 1

# Digit check
if any(char.isdigit() for char in password):
    score += 1

# Symbol check
if any(char in string.punctuation for char in password):
    score += 1

# Strength evaluation
if score <= 2:
    strength = "WEAK"
elif score == 3 or score == 4:
    strength = "MEDIUM"
else:
    strength = "STRONG"

print("\nPassword Strength:", strength)
print("Score:", score, "/ 5")
