# 1.write a program to input a number from the user and check whether it is even or odd.

number = int(input("enter a number:"))

if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")

# 2.write a program that asks the user for their age and prints whether they are eligible to vote(18 years or older).

age = int(input("enter your age:"))
if age >= 18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")

# 3.write a program to check whether a given age is a valid age or not.(0-150)

age = int(input("enter your age:"))
if age >= 0 and age <= 150:
    print("your age is valid")
else:
    print("your age is invalid")

# 4.write a program to input a character and check whether it is a vowel (a, e, i,o, u) or a consonent.

char = input("enter a character:")

if char in "aeiouAEIOU":
     print(f"{char} is vowel")
else:
     print(f"{char} is consonant")

# 5.write a program to check if a number entered is divisible by 5 or not

number = int(input("enter a number:"))
if number % 5 == 0:
    print(f"{number} is divisible by 5")
else:
    print(f"{number} is not divisible by 5")



# 6.write a program that inputs a student's marks and prints 'Pass' if marks are 40 or more, otherwise prints 'Fail'.

marks = int(input("Enter the marks obtained:"))

if marks >= 40:
    print("pass")
else:
    print("fail")


#7. write a program to check whether a number lies between 10 and 50 (inclusive).

number = int(input("enter a number:"))
if number >= 10 and number <= 50:
    print(f"{number} lies between 10 and 50")
else:
    print(f"{number} does not lies between 10 and 50")


#8. write a program to check whether a string entered by the user is a palindrome

import re

user = input("enter a words to check whether it is palindrome:").lower().strip()
user = re.sub(r'[^a-zA-Z0-9]', '', user)

if user == user[::-1]:
    print(f"{user} is a palindrome")
else:
    print(f"{user} is not a palindrome")


# 9.write a program to validate whether an email ends with '@gmail.com'.

email = input("enter your email:")
if email.endswith("@gmail.com"):
    print("valid")
else:
    print("invalid")

 