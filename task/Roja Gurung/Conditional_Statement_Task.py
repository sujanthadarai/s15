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


# 10.write a program to input two numbers and print which one is greater. if both are equal, print it.

first_number = float(input("enter first number:"))
second_number = float(input("enter second number:"))

if first_number > second_number:
    print(f"{first_number} is greater")
elif second_number > first_number:
    print(f"{second_number} is greater")
else:
    print("both are equal")


# 11.write a program to input a number and determine whether it is positive, negative, or zero.

number = float(input("Enter a number:"))

if number > 0:
    print(f"{number} is positive")
elif number < 0:
    print(f"{number} is negative")
else:
    print(f"{number} is zero")



# 12.write a program where if the total shopping bill is greater than 1000, apply a 10% discount and print the final amount.

bill = float(input("enter your bill amount:"))

if bill > 1000:
    disounted_price = bill * 0.10
    final_price = bill - disounted_price
    print (f" your bill was {bill}, o after applying 10 % discount, final amount is {final_price}")

else:
    print(f"your net bill is {bill}")



# 13.write a python program to create a simple calculator that takes two numbers (num1 and num2) and operator (+,-,*./) s input from the user. Perform the corr operation based on the given operatore using elif statements.


first_number = input("Enter first number: ")
second_number = input("Enter second number: ")

if first_number.replace("-", "", 1).replace(".", "", 1).isdigit() and second_number.replace("-", "", 1).replace(".", "", 1).isdigit():
    first_number = float(first_number)
    second_number = float(second_number)

    print("******************************************")

    print("Please enter + for Addition")
    print("Please enter - for Subtraction")
    print("Please enter * for Multiply")
    print("Please enter / for Divide")

    operator = input("Enter operator: ")
    print("******************************************")

    if operator == "+":
        addition = first_number + second_number
        print(f"Addition of {first_number} and {second_number} is {addition}")

    elif operator == "-":
        subtraction = first_number - second_number
        print(f"Subtraction of {first_number} and {second_number} is {subtraction}")

    elif operator == "*":
        multiplication = first_number * second_number
        print(f"Multiplication of {first_number} and {second_number} is {multiplication}")

    elif operator == "/":
        if second_number != 0:
            division = first_number / second_number
            print(f"Division of {first_number} and {second_number} is {division}")
        else:
            print("cannot be divided by zero")
    else:
        print("Invalid operator")

else:
    print("Please select numbers only")



'''14. program to input marks and assign grades based on the following conditions
- 90 and above -> grade A
- 80 and above -> grade B
- 70 and above -> grade C
- 60 and above -> grade D
- Below 6= -> Fail
'''

marks = int(input("Enter student marks:"))

if marks >= 90:
    print(" Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Fail")



#15. write a program to input three numbers and print the largest among them.

num1 = int(input("Enter first number:"))
num2 = int(input("Enter Second number:"))
num3 = int(input("Enter third number"))

if num1 > num2 and num1 > num3:
    print(f"{num1} is greater than {num2} and {num3}")

elif num2 > num1 and num2 > num3:
    print(f"{num2} is greater than {num1} and {num3}")

else:
    print(f"{num3} is greater than {num1} and {num2}")



#16. write a program to validate a login system. if username is 'admin' and password is '1234', print 'login successful', else print 'invalid credentials'.

username = input ("Enter your username:")
password = input ("Enter your password:")

if username == 'admin' and password == '1234':
    print("login succesful")

else:
    print("Invalid credentials")


#17.write a program that takes three sides of a triangle and checks whether the sides can form a valid triangle.
note: valid if sum of two sides is greater than third side

side1 = float(input("Enter side 1:"))
side2 = float(input("Enter side 2:"))
side3 = float(input("Enter side 3:"))

if side1 + side2 > side3 or side2 + side3 > side1 or side1 + side3 > side2:
    print("Valid triangle")

else:
    print("Invalid triangle")


'''
18. write a program that calculates an electricity bill based on units consumed:
• Units <= 100 : Rate = Rs. 5 per unit
• Units 101 - 200 : Rate = Rs. 7 per unit
• Units > 200 : Rate = Rs. 10 per unit
'''

units = float(input("Enter the units consumed:"))

if units <= 100:
    net_amount = units * 5

    print(f"your electricity bill is {net_amount}")

elif units >= 101 and units<= 200:
    net_amount = units * 7

    print(f"your electricity bill is {net_amount}")

else:
    net_amount = units * 10
    print(f"your electricity bill is {net_amount}")


# 19.write a program to check if a student gets a scholarship. (if marks > 85 and attendance > 75%)

marks = float(input("Enter the marks obtained by the student:"))
attendance = int(input("Enter the attendance percentage of the student:"))

if marks > 85 and attendance > 75 :
    print("This student is eligible for scholarship.")

else:
    print("this student is not eligible for scholarship")


'''
20.Write a program to input temperature and classify it:
• Above 30°C → Hot
• Between 15°C-30°C → Warm
• Below 15°C → Cold
'''

temp = float(input("Enter the temperature:"))

if temp > 30:
    print("Hot")
elif temp > 15 and temp < 30:
    print(" warm")
else:
    print("Cold")



''' 21.Write a program to check whether a given year is a century year
(year ends with 00).'''

century_year = input("enter year:")

if century_year.isdigit():
    century_year = int(century_year)

    if century_year % 100 == 0:
        print(f"{century_year} is century year")

    else:
        print("it is not century year")
else:
    print("Enter valid year")


'''
22.Write a program to give a movie ticket discount:
• Age < 12 or Age > 60 → Discount applies
• Otherwise → No discount
'''

age = int(input("Enter your age:"))

if age < 12 or age > 60:
    print("you are eligible for discount.")

else: 
    print("you are not eligible for discount.")


'''
23.Write a program to determine employee bonus:
• Bonus is awarded only if experience > 2 years AND performance rating > 7
'''

experience = input("Enter number of experience:")
performance = input("Enter the performance rating:")

if experience > 2 and performance > 7:
    print("bonus awarded.")

else:
    print("no bonus")




'''
24.Write a program to check whether a given year is a leap year.
• Divisible by 4 → Leap year, UNLESS:
• Divisible by 100 → NOT a leap year, UNLESS:
• Also divisible by 400 → IS a leap year
Note: Example: 2000 and 2400 are leap years; 1900 and 2100 are N
'''

year = input("Enter a year:")

if year.isdigit():
    year = int(year)

    if year % 4 == 0:
        print(f"{year} is a leap year")

    elif year % 100 == 0:
        print(f"{year} is not a leap year")

    elif year % 400 == 0:
        print(f"{year} is a leap year")

else:
    print("Enter a valid nuber")



'''
25.Extended Leap Year Task — Given a year, return True if it is a leap year,
otherwise return False, following the Gregorian
calendar rules:
• The year can be evenly divided by 4 → Leap year, unless:
• The year can be evenly divided by 100 → NOT a leap year, unless:
• The year is also evenly divisible by 400 → IS a leap year
Note: Years 2000, 2400 are leap years. Years 1800, 1900, 2100, 2200, 2300, 2500
are NOT leap years.
'''

year = input("Enter a year: ")

if year.isdigit():
    year = int(year)

    if year % 400 == 0:
        print(True)

    elif year % 100 == 0:
        print(False)

    elif year % 4 == 0:
        print(True)

    else:
        print(False)

else:
    print("Enter a valid number")