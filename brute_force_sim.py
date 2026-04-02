# brute_force_sim.py
# This file simulates a brute-force password attack

import string
import itertools

# Target password (small for demo)
target_password = input("Enter a small password (max 2 chars): ")

# Characters to try
characters = string.ascii_lowercase

attempts = 0
found = False

# Try all combinations of length 1 and 2
for length in range(1, 3):
    for guess in itertools.product(characters, repeat=length):
        attempts += 1
        guess_password = "".join(guess)

        if guess_password == target_password:
            print("\n[+] Password cracked!")
            print("Password:", guess_password)
            print("Attempts:", attempts)
            found = True
            break
    if found:
        break

if not found:
    print("\n[-] Password not cracked")
