# print("my work done")
# #git log --pretty=format:"%an|%ad|%s"
a=input("enetr the string")
if a==a[::-1]:
    print(" a is palindrome")
else:
    print("a is not palindrome")

#Task 2. Write a program that asks the user for their age and prints whether they are eligible to vote (18 years or older).

age=int(input("enter the your age: "))
if age>=18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")

#Task 3. Write a program to check whether a given age is a valid age or not.

b=int(input("enter the age:"))

if b>=0 and b<=130:
    print("valid age")
else:
    print("invalid age")

#Task 6. Write a program that inputs a student's marks and prints 'Pass' if marks are 40 or more, otherwise prints 'Fail'.

marks=int(input("enter the your marks: "))

if marks >= 40:
    print("congratulation ! you are pass")
else:
    print('sorry,you are fail')

