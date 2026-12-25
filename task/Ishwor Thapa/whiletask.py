
'''a=20
while a>0:
 print("hello softyatri",a)
 a -=1 #step
 '''


#Assignment
#Q1)Write a program to print numbers from 1 to 10 using a while loop.
#Hint: Initialize a counter variable before the loop and increment it inside the loop body.
'''a = 1
while a <= 10:
    print(a)
    a +=1
'''
#Q2)Continuously prompt the user for input.
#Exit the loop only when the user types 'stop'. Expected Output Enter something (or 'stop' to quit): hello
#You entered: hello Enter something (or 'stop' to quit): stop Program ended.
'''while True:
    char = input("Enter something (or 'stop' to quit): ")
    if char == "stop":
        print("Program ended.")
        break
    print(f"You entered: {char}")
'''

#Q3)Mobile PIN Verification (3 Attempts) Intermediate Simulate a PIN verification system. 
#The user gets exactly 3 attempts. 
# Show an error message after each wrong attempt and 
# lock the account when all attempts are exhausted.
#Expected Output Enter your PIN: 
#0000 Wrong PIN. 2 attempt(s) left. 
# Enter your PIN: 1111 Wrong PIN. 1 attempt(s) left. 
# Enter your PIN: 1234 Access Granted! Welcome. 
# Hint: Use a counter variable and a break statement to exit early on success.
'''
pin = "6229"
a = 3
while a >= 1:
    char = input("Enter your pin: ")
    if char == pin:
        print("Access Granted! Welcome.")
        break
    else:
        a -= 1
        if a > 0:
            print(f"Wrong Pin. {a} attempt(s) left.")
        else:
            print("Account locked. Too many failed attempts.")

'''
#Q4)Given a number, calculate the sum of all its individual digits. 
# Expected Output 
# Enter a number: 1234 
# Sum of digits: 10 
# Hint: Use % 10 to extract the last digit and // 10 to remove it. 
# Repeat until the number reaches 0.
'''
num = int(input("Enter a number: "))
total = 0
while num > 0:
    digit = num % 10     
    total += digit      
    num //= 10            

print(f"Sum of digits: {total}")
'''

#Q5)Print all even numbers from 2 to 20 using a while loop. 
# Expected Output 2  4  6  8  10  12  14  16  18  20 
# Hint: Start at 2 and increment by 2 each iteration.
'''
a=2
while a<=20:
    print(a, end=" ")
    a +=2
'''

#Q6)Section B — While Loop: Number Challenges 
# Reverse a Number  
# Convert a number into its reverse using a while loop. 
# Do not use string slicing or any built-in reverse method.
#1234-> 4321
#Expected Output Enter a number: 1234
#Reversed number: 4321 
# Hint: Use % 10 to extract the last digit, then build the reversed number by multiplying by 10.
'''
num=int(input("Enter a number:"))
reverse=0
while num>0:
    digit=num % 10
    reverse= reverse*10 + digit
    num //= 10
print(f"reversed is {reverse}")
'''


#Q7)Count the Digits of a Number 
#Find how many digits are in a given number. Do not convert the number to a string. 
#56789-> 5 digits 
# Expected Output 
# Enter a number: 56789 56789 has 5 digit(s) 
# Hint: Keep dividing by 10 and count iterations until the number reaches 0.
'''
num=int(input("enter a number:"))
original=num
count=0
if num==0:
    count=1
else:
    while num>0:
        digit=num % 10
        count +=1
        num //= 10
print(f"{num} has {count} number of digits ")
'''
#Section C — Nested Loops & if Statement Inside Loop 
#Q8)Find Smallest and Largest (No Built-in Methods)
# Given the list below, find the smallest and largest values 
# without using min(), max(), or sort(). 
# a = [8, 3, 5, 12, 5, 8, 9, 19] 
# Expected Output Smallest: 3 
# Largest : 19 
# Hint: Assume the first element is both smallest and largest, then update as you iterate.
'''
a = [8, 3, 5, 12, 5, 8, 9, 19]
smallest = a[0]
largest = a[0]
i = 0

while i < len(a):
    if a[i] < smallest:
        smallest = a[i]
    if a[i] > largest:
        largest = a[i]
    i += 1

print(f"Smallest: {smallest}")
print(f"Largest : {largest}")
'''

#Q9)Print String Character by Character 
#Using a while loop and an index variable, 
#print each character of the string below one by one. 
#output = "my name is sujan" 
# Expected Output my name is sujan 
# Hint: Use an index variable starting at 0 and access output[i] inside the loop.

'''
output = "my name is sujan"
i = 0

while i < len(output):
    print(output[i])
    i += 1
'''

#Q10)Multiplication Table using Nested Loops
#Display a multiplication table for numbers 1 to 5 
# (each up to x10) using nested while loops. 
# Expected Output 1 x  1 =  1   1 x  2 =  2   ...  
#  1 x 10 = 10 2 x  1 =  2   2 x  2 =  4   ...   
# 2 x 10 = 20 ... 
# Hint: The outer loop controls which table is printed; 
# the inner loop runs from 1 to 10.

'''
table = 1

while table <= 5:
    i = 1
    while i <= 10:
        product = table * i
        print(f"{table} x {i:2d} = {product:2d}", end="   ")
        i += 1
    print() 
    table += 1

'''


#Q11)Display All Prime Numbers Within an Interval 
#A prime number is a number greater than 1 with no divisors other than 1 and itself.
#Write a program that finds all prime numbers between a given start and end.
#Expected Output [11, 13, 17, 19] Expected result Prime numbers between 10 and 20: [11, 13, 17, 19] 
#Hint: For each number in the range, use an inner while loop to test divisibility. 
#A number is prime if no divisor from 2 to (number - 1) divides it evenly. 
#Bonus: Optimize by checking divisors only up to the square root of the number.

