# dictionary_generator.py
# This file generates a custom password dictionary (wordlist)

# Ask user for basic inputs
name = input("Enter a name: ").lower()
year = input("Enter birth year (e.g., 1999): ")

# Common password patterns
common_words = ["password", "admin", "welcome", "login"]

# List to store generated passwords
wordlist = []

# Basic combinations
wordlist.append(name)
wordlist.append(name + year)
wordlist.append(name + "123")
wordlist.append(name.capitalize() + "@123")
wordlist.append(name.replace("a", "@"))

# Add common passwords
for word in common_words:
    wordlist.append(word)
    wordlist.append(word + "123")

# Remove duplicates using set
wordlist = list(set(wordlist))

# Write wordlist to a file
with open("wordlist.txt", "w") as file:
    for password in wordlist:
        file.write(password + "\n")

print("\n[+] Wordlist generated successfully!")
print("[+] Saved as wordlist.txt")

