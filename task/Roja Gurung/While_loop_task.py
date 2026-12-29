"1.Write a program to print numbers from 1 to 10 using a while loop."

# num = 1

# while num <= 10:
#     print(num)
#     num+=1

"2.Continuously prompt the user for input. Exit the loop only when the user types 'stop'."

# user = ""

# while user != "stop":
#     user = input("Enter Something:")

"3.Simulate a PIN verification system. The user gets exactly 3 attempts. Show an error message after each wrong attempt and lock the account when all attempts are exhausted."

# pin = "135"
# attempt = 1

# while attempt <=3:
#     user = input("Enter your pin:")

#     if user == pin:
#         print("access granted!")
#         break
#     else:
#         print("Wrong Pin")
#         attempt = attempt + 1
#         print(f"Attempts left:", 3 - (attempt-1))

# if attempt >3:
#     print("Account locked!")


"4.Given a number, calculate the sum of all its individual digits"

# num = int(input("Enter a number:"))
# total =0

# while num > 0:
#     digit = num %10
#     total = total + digit
#     num = num // 10

# print(f"Sum of digits:",total)

"5.Print all even numbers from 2 to 20 using a while loop."

# numbers = 2

# while numbers < 21:
#     print(numbers)
#     numbers+=2

"6.Convert a number into its reverse using a while loop. Do not use string slicing or any built-in reverse method."

# user = int(input("Enter a number:"))
# rev = 0

# while user > 0:
#     digit = user % 10
#     rev = rev * 10 + digit
#     user = user // 10

# print(rev)

"7.Find how many digits are in a given number. Do not convert the number to a string."

# user = int(input("enter a number:"))
# count = 0

# while user > 0:
#     user = user // 10
#     count += 1

# print("Number of digits:", count)

"8.Given the list below, find the smallest and largest values without using min(), max(), or sort()."

# a = [8,3,5,12,5,8,9,19]
# smallest = a[0]
# largest = a[0]

# for i in a:
#     if i < smallest:
#         smallest = i

#     elif i > largest:
#         largest = i

# print("Smallest number:", smallest)
# print("Largest number:", largest)

"9.Using a while loop and an index variable, print each character of the string below one by one."

# output = "My name is Roja"
# i = 0

# while i < len(output):
#     print(output[i])
#     i += 1

"10.Display a multiplication table for numbers 1 to 5 (each up to x10) using nested while loops."

# i = 1
# while i <= 5:
#     j = 1

#     while j <= 10:
#         print(f"{i}*{j}={i*j}")
#         j += 1

#     print()
#     i += 1

"11.A prime number is a number greater than 1 with no divisors other than 1 and itself. Write a program that finds all prime numbers between a given start and end."



