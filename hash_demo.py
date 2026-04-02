# hash_demo.py
# This file demonstrates password hashing using SHA-256

import hashlib

# Ask user for password
password = input("Enter a password to hash: ")

# Convert password to bytes
password_bytes = password.encode()

# Create SHA-256 hash
hashed_password = hashlib.sha256(password_bytes).hexdigest()

print("\nOriginal Password:", password)
print("SHA-256 Hash:", hashed_password)
