
#Task 2. Write a program that asks the user for their age and 
# prints whether they are eligible to vote (18 years or older).
'''
age=int(input("enter your age:"))
if age>=18:
    print("Elligible to vote")
else:
    print("Not Elligible to vote")
'''
'''
#Task 3. Write a program to check whether a given age is a valid age or not.
#  Note: A valid age is typically between 0 and 150 (inclusive).
age=int(input('enter your age:'))
if age>=0 and age<=150:
    print("Your age is valid.")
else:
    print("Age is not valid")
'''

#Task 6. Write a program that inputs a student's marks
#and prints 'Pass' if marks are 40 or more, otherwise prints 'Fail'.
'''

marks=int(input("enter student's mark:"))
if marks>=40:
    print("Pass")
else:
    print("Fail")
'''

#Task 7. Write a program to check whether a number lies 
# between 10 and 50 (inclusive).
'''
num=int(input("Enter number:"))
if num>=10 and num<=50:
    print("Number lies in between 10 and 50")
else:
    print("Number doesnot lie in between 10 and 50")
'''

#Task 9. Write a program to validate whether an email ends with '@gmail.com'.
'''
email = input("enter email: ").strip().lower()
if email.endswith("@gmail.com") and len(email) > len("@gmail.com"):
    print("valid email")
else:
    print("Invalid")
 '''
#Task 10. Write a program to input two numbers and print which one is greater. If both are equal, print that they are equal.
'''
num1=int(input("enter first number:"))
num2=int(input("enyter second number:"))
if num1>num2:
    print(f"greater is {num1}")
elif num1==num2:
    print("they are equal")
else:
    print(f"{num2} is greater")
'''

#Task 11. Write a program to input a number and determine whether it is positive, negative, or zero.
'''
num=int(input("enter a number:"))
if num==0:
    print(f"{num} is zero")
elif num>0:
    print(f"{num} is positive")
else:
    print(f"{num} is negative")
'''
'''
#Task 12. Write a program where if the total shopping bill is greater 
#than 1000, apply a 10% discount and print the final amount.
totalprice=float(input("enter total price:"))
if totalprice>1000:
    discount=0.1*totalprice
    totalprice -=discount
    print(f"final price is:{totalprice:.2f}")
else:
    print(f"Final price is:{totalprice:.2f}")
'''

#Task 13. Write a Python program to create a simple calculator that
#  takes two numbers (num1 and num2) and an operator (+, −, ×, ÷) as 
# input from the user. Perform the corresponding operation based on the 
# given operator using elif statements. 
# Note: Handle division by zero appropriately.

'''
num1=float(input("enter first number:"))
num2=float(input("enter second number:"))
print("""
       1 for '+'
       2 for '-'
       3 for '*'
       4 for '/'
    """)
operator=input("enter your choice['1','2','3','4']:")
if operator=="1":
    print(f"{num1+num2:.2f}")
elif operator=="2":
    print(f"{num1-num2:.2f}")
elif operator=="3":
    print(f"{num1*num2:.2f}")
elif operator=="4":
    if num2==0:
        print("undefined")
    else:
        print(f"{num1/num2 :.2f}")
else:
    print("Invalid choice.Try Again")

'''

#Task 14. Write a program to input marks and assign grades based on the following conditions:
# • 90 and above → Grade A 
# • 80 and above → Grade B 
# • 70 and above → Grade C
# • 60 and above → Grade D 
# • Below 60 → Fail
'''

marks=int(input("enter marks:"))
if marks>=90:
    print("Grade A")
elif marks>=80 and marks<90:
    print("Grade B")
elif marks>=70 and marks<80:
    print("Grade C")
elif marks>=60 and marks<70:
    print("Grade D")
else:
    print("Fail")
'''

#Task15. Write a program to input three numbers and print the largest among them.
'''
num1=float(input("enter first number:"))
num2=float(input("eneter second number:"))
num3=float(input("enter third number:"))
if num1>num2 and num1>num3:
    print(f"Greater is {num1:.2f}")
elif num2>num1 and num2>num3:
    print(f"Greater number is {num3:.2f}")
else:
    print(f"Greater number is {num3:.2f}")
'''

#Task 16. Write a program to validate a login system. 
#If username is 'admin' and password is '1234', print 'Login Successful',
#  else print 'Invalid Credentials'.
'''
username=input("enter username:")
password=input("enter password:")
if username=="admin" and password=="1234":
    print("Login Successful")
else:
    print("Invalid Credentials")
'''

#Task 17. Write a program that takes three sides of a triangle 
#and checks whether the sides can form a valid triangle.
#Note: A triangle is valid if the sum of any two 
# sides is greater than the third side.
'''
s1=int(input("enter one side of triangle:"))
s2=int(input("enter second side of triangle:"))
s3=int(input("enter third side of triangle:"))

if s1>0 and s2>0 and s3>0 and s1+s2>s3 and s1+s3>s2 and s2+s3>s2:
    print("Valid Triangle")
else:
    print("Invalid Triangle")
'''

#Task 18. Write a program that calculates an electricity bill based on units consumed:
# • Units ≤ 100 : Rate = Rs. 5 per unit 
# • Units 101 – 200 : Rate = Rs. 7 per unit 
# • Units > 200 : Rate = Rs. 10 per unit
'''
previous=int(input("enter previous unit reading:"))
new=int(input("enter current unit reading:"))
consumed=new-previous
print(f"units consumed is {consumed}" )
if consumed<=100:
    total=consumed*5
    print(f"At Rs.5 per unit rate, your bill is {total}")
elif consumed >= 101 and consumed <=200:
    total=consumed*7
    print(f"At Rs.7 per unit rate, your bill is {total}")
else:
    total=consumed*10
    print(f"At Rs.10 per unit rate, your bill is {total}")

'''
#Task 19. Write a program to check if a student gets a scholarship. 
#• Scholarship is granted if marks > 85 AND attendance > 75%
'''
marks = float(input("Enter marks: "))
attendance = float(input("Enter attendance percentage: "))

if marks > 85 and attendance > 75:
    print("Scholarship granted")
else:
    print("Scholarship not granted")
'''
#Task 20. Write a program to input temperature and classify it:
#• Above 30°C → Hot 
#• Between 15°C–30°C → Warm 
#• Below 15°C → Cold
'''
temperature=int(input("Enter temperature in Celsius:"))
if temperature>=30:
    print("Hot 🥵")
elif temperature>=15 and temperature<30:
    print("Warm 🥳")
else:
    print("Cold 🥶")
'''

#Task 21. Write a program to check whether a given year 
# is a century year (year ends with 00).
'''
year = int(input("Enter a year: "))

if year % 100 == 0:
    print("Century year")
else:
    print("Not a century year")
'''

#Task 22. Write a program to give a movie ticket discount: 
# • Age < 12 or Age > 60 → Discount applies 
# • Otherwise → No discount
'''
age = int(input("Enter age: "))

if age < 12 or age > 60:
    print("Discount applies")
else:
    print("No discount")
'''

#Task 23. Write a program to determine employee bonus: 
# • Bonus is awarded only if experience > 2 years AND performance rating > 7
'''
experience = float(input("Enter years of experience: "))
rating = float(input("Enter performance rating: "))

if experience > 2 and rating > 7:
    print("Bonus awarded")
else:
    print("No bonus")
'''

#Task 24. Write a program to check whether a given year is a leap year. 
# • Divisible by 4 → Leap year, UNLESS: 
# • Divisible by 100 → NOT a leap year, UNLESS: 
# • Also divisible by 400 → IS a leap year 
# Note: Example: 2000 and 2400 are leap years; 1900 and 2100 are NOT.
'''
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap year")
else:
    print("Not a leap year")
'''
#Task 25. Extended Leap Year Task — Given a year, 
# return True if it is a leap year, 
# otherwise return False, following the Gregorian calendar rules: 
# • The year can be evenly divided by 4 → Leap year, unless: 
# • The year can be evenly divided by 100 → NOT a leap year, unless: 
# • The year is also evenly divisible by 400 → IS a leap year 
# Note: Years 2000, 2400 are leap years. 
# Years 1800, 1900, 2100, 2200, 2300, 2500 are NOT leap years.
'''
year = int(input("Enter a year: "))

if year % 400 == 0:
    print(True)
elif year % 100 == 0:
    print(False)
elif year % 4 == 0:
    print(True)
else:
    print(False)
'''