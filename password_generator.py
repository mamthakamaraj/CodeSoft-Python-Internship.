# Advanced Password Generator Program

import random
import string

print("===================================")
print("      PASSWORD GENERATOR")
print("===================================")

user_name = input("Enter your name: ")
length = int(input("Enter password length: "))

print("\nSelect Password Complexity")
print("1. Letters Only")
print("2. Letters and Numbers")
print("3. Letters, Numbers and Symbols")

choice = input("Enter your choice (1/2/3): ")

letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

password = ""

if choice == "1":
    characters = letters

elif choice == "2":
    characters = letters + numbers

elif choice == "3":
    characters = letters + numbers + symbols

else:
    print("Invalid Choice")
    exit()

for i in range(length):
    password += random.choice(characters)

print("\n===================================")
print("User Name :", user_name)
print("Password Length :", length)
print("Generated Password :", password)
print("===================================")

if len(password) >= 12:
    print("Password Strength : Strong")
elif len(password) >= 8:
    print("Password Strength : Medium")
else:
    print("Password Strength : Weak")

print("Thank you for using Password Generator!")