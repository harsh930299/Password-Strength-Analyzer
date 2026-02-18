
from zxcvbn import zxcvbn
from wordlist import generate_wordlist
import math
password = input("Enter password: ")

result = zxcvbn(password)

print("Password Score (0-4):", result['score'])
strength = ["Very Weak", "Weak", "Moderate", "Strong", "Very Strong"]
print("Strength Level:", strength[result['score']])

entropy = len(password) * math.log2(94)
print("Estimated Entropy:", round(entropy, 2), "bits")


print("Crack Time:", result['crack_times_display']['offline_fast_hashing_1e10_per_second'])

choice = input("Do you want to generate custom wordlist? (yes/no): ")

if choice.lower() == "yes":
    name = input("Enter your name: ")
    pet = input("Enter pet name: ")
    year = input("Enter birth year: ")

    wordlist = generate_wordlist(name, pet, year)

    with open("custom_wordlist.txt", "w") as file:
        for word in wordlist:
            file.write(word + "\n")

    print("Wordlist saved successfully as custom_wordlist.txt")
