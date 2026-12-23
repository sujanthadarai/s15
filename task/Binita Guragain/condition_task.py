# # Write a program to input a number from the user and check whether it is even or odd.
a=12
n=int(input("enter the numbers"))
if n%2==0:
    print("number is even")
else:
    print("number is odd")
        

# Write a program to input a character and check whether it is a vowel (a, e, i, o, u) or a consonant.

a=input("enter the character:")
# b="aeiou"
if a in "aeiou":
    print("it is vowel")
  










# # Write a program to check if a number entered by the user is divisible by 5 or not.

a=int(input("enter the numbers"))
if a%5==0:
    print("it is divisible by 5")
else:
    print("it is not")    

# Write a program to check whether a string entered by the user is a palindrome (same forward and backward).

a=input("enter the text")
if a==a[::-1]:
    print("it is palindrome")
else:
    print("it is not")    

# # Task 2. Write a program that asks the user for their age and prints whether they are eligible to vote (18 years or older).

age=int(input("enter the your age: "))
if age>=18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")  



# # Task 3. Write a program to check whether a given age is a valid age or not.

a=int(input("enter the age:"))

if 0 <=a <=150:
    print("valid age")
else:
    print("invalid age")    


# # Task 6. Write a program that inputs a student's marks and prints 'Pass' if marks are 40 or more, otherwise prints 'Fail'.

marks=int(input("enter the your marks: "))

if marks >= 40:
    print("pass")
else:
    print('fail')    

# Task 7.
#  Write a program to check whether a number lies between 10 and 50 (inclusive).

a=int(input("enter the value:"))
if 10 <=a <=50:
    print("num is lies between 10 and 50")
else:
    print("not")    


# # Task 9. Write a program to validate whether an email ends with C.

email=input("enter your email:")


if email.endswith("@gmail.com"):
    print("it is valid")
else:
    print("invalid")   


# Task 10. Write a program to input two numbers and print which one is greater. If both are equal, print that they are equal.

a=int(input("enter the number:"))
b=int(input("enter the number:"))
if a>b:
    print("the greater value is a")

elif a==b:
    print("they are equal")
else:
    print("the greater value is b")


# # Task 11. 
# # Write a program to input a number and determine whether it is positive, negative, or zero.

num=int(input("enter the numbers:"))
if num>0:
    print("the number is positive")
elif num<0:
    print("the number is negative")
else:
    print("the value is zero")     


# Task 12. Write a program where if the total shopping bill is greater than 1000, apply a 10% discount and print the final amount

bill = float(input("Enter your total shopping bill: "))

if bill > 1000:
    discount = bill * 10 / 100
    final_amount = bill - discount
else:
    final_amount = bill

print("Final amount:", final_amount)
        

# Task 13.
#  Write a Python program to create a simple calculator that takes two numbers (num1 and num2) and an operator (+, −, ×, ÷) as input from the user. Perform the corresponding operation based on the given operator using elif statements.

num1=float(input("Enter the number: "))
num2=float(input("Enter the number: "))

operator=input("Enter the operator['+','-','*','/']: ")

if operator=='+':
    print("Results: ",num1+num2)
elif operator=='-':
    print("Results:",num1-num2)
elif operator=='*':
    print("Results:",num1*num2)
elif operator == '/':
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator") 



# Task 14.
# Write a program to input marks and assign grades based on the following conditions: • 90 and above → Grade A • 80 and above → Grade B • 70 and above → Grade C • 60 and above → Grade D • Below 60 → Fail

marks=float(input("Enter the marks: "))

if marks>=90:
    print("Grade A")
elif marks>=80:
    print("Grade B")
elif marks>=70:
    print("Grade C")
elif marks>=60:
    print("Grade D")
else:
    print("fail")                


# Task 15.
#  Write a program to input three numbers and print the largest among them.

a=float(input("enter the number: "))
b=float(input("enter the number: "))
c=float(input("enter the number: "))

if a>=b and a>=c:
    print("a is greater ")
elif b>=a and b>=c:
    print("b is greater ")
else:
    print("c is greater")        


# Task 16.
#  Softyatri Pvt Ltd 
# Write a program to validate a login system. If username is 'admin' and password is '1234', print 'Login Successful', else print 'Invalid Credentials'.
print("WELCOME TO SOFTYATRI PVT LTD")
username=input("enter the username: ")
password=(input("ehter the password: "))

if username=='admin' and password=='1234':
    print("login successfully")
else:
    print("invalid Credentials")    

             

# Task 17. 
# Write a program that takes three sides of a triangle and checks whether the sides can form a valid triangle. Note: A triangle is valid if the sum of any two sides is greater than the third side.

a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

if a + b > c and a + c > b and b + c > a:
    print("Valid Triangle")

else:
    print("Invalid Triangle")



# Task 18. 
# Write a program that calculates an electricity bill based on units consumed: • Units ≤ 100 : Rate = Rs. 5 per unit • Units 101 – 200 : Rate = Rs. 7 per unit • Units > 200 : Rate = Rs. 10 per unit

# units=float(input("Enter the unit of bill of electricity: "))

if unit<=100:
    bills= unit*5
    
elif unit <=200:
    bills=unit*7
   
else:
    bills=unit*10
print("Total electricity bill: Rs.", bills)   
    

# Task 19.
#  Write a program to check if a student gets a scholarship. • Scholarship is granted if marks > 85 AND attendance > 75%

marks=float(input("enter your marks: "))
attendence=int(input("enter the attendence: "))

if marks > 85 and attendence > 75:
    print("Scholarship is granted:")

else:
    print("Scholarship is not granted")    

# Task 20. 
# Write a program to input temperature and classify it: • Above 30°C → Hot • Between 15°C–30°C → Warm • Below 15°C → Cold

temp=float(input("Enter current temperature: "))

if temp>30:
    print("HOT")
elif 15 <= temp >=30:
    print("WARM")
elif temp<15:
    print("COLD")    

# Write a program to check whether a given year is a century year (year ends with 00).


year=int(input("Enter the year: "))

if year % 100==0:
    print("century year")

else:
    print("Not a century year")    


# Task 22. 
# Write a program to give a movie ticket discount: • Age < 12 or Age > 60 → Discount applies • Otherwise → No discount
age=int(input("enter the  age: "))

if age < 12 or age > 60:
    print("discount applies")
else:
    print("No discount")    

# Task 23.
#  Write a program to determine employee bonus: • Bonus is awarded only if experience > 2 years AND performance rating > 7

experience=float(input("enter your experience years: "))
performance_rating=float(input("enter your performance rating: "))

if experience > 2 and performance_rating > 7:
    print("Bonus is awarded")
else:
    print("Bonus is not awarded")  


# Task 24. 
# Write a program to check whether a given year is a leap year. • Divisible by 4 → Leap year, UNLESS: • Divisible by 100 → NOT a leap year, UNLESS: • Also divisible by 400 → IS a leap year

year=int(input("enter the year: "))

if year%400==0:
    print("leap year")
elif year % 100 ==0:
    print(" Not a leap year")
elif year % 4==0:    
    print("leap year") 
else:
    print("Not a leap year")   
    

# Task 25. 
# Extended Leap Year Task — Given a year, return True if it is a leap year, otherwise return False, following the Gregorian calendar rules: • The year can be evenly divided by 4 → Leap year, unless: • The year can be evenly divided by 100 → NOT a leap year, unless: • The year is also evenly divisible by 400 → IS a leap year


year=int(input("enter the year: "))

if year%400==0:
    print("TRUE")
elif year % 100 ==0:
    print("FALSE")
elif year % 4==0:    
    print("TRUE") 
else:
    print("FALSE") 



