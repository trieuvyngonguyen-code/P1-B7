import random

a = (int(input("Enter your password length: ")))
b = (int(input("Enter your password count: ")))

letters = "abcdefghijklmnopqrsvutwsyz"
numbers = "0123456789"
symbols = "!@#$%^&*()"

while a < 4:
    a = (int(input("Enter your password length: ")))

password = ""
for i in range(b):
    for i in range(a):
        if i == 0:
            password += random.choice(letters.upper())
        elif i == 1:
            password += random.choice(letters)
        elif i == 2:
            password += random.choice(numbers)
        elif i == 3:
            password += random.choice(symbols)
        else:
            password += random.choice(letters + numbers + symbols + letters.upper())
    password += '\n'
print("Your password: ", password)