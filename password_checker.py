
import re

password = input("Enter a sample password: ")

score = 0

if len(password) >= 8:
    score += 1

if re.search("[A-Z]", password):
    score += 1

if re.search("[a-z]", password):
    score += 1

if re.search("[0-9]", password):
    score += 1

if re.search("[!@#$%^&*]", password):
    score += 1

if score <= 2:
    print("Password Strength: Weak")
elif score <= 4:
    print("Password Strength: Medium")
else:
    print("Password Strength: Strong")
