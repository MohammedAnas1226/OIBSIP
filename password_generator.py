import random
import string

print("===================================")
print(" Mohammed Anas Password Generator ")
print("===================================")

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password = password + random.choice(characters)

print("\nGenerated Password:")
print(password)

print("\nThank you for using Mohammed Anas Password Generator")