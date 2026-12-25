'''

Find how many digits are in a given number. Do not convert the number 
to a string.

56789 -> 5 digits

Expected Output
Enter a number: 56789
56789 has 5 digit(s)

Hint: Keep dividing by 10 and count iterations until the number reaches 0.

'''

number = int(input("Please enter a number: "))
original_number = number  # Store the original number for final output
count = 0

while number > 0:
    number = number // 10
    count += 1

print(f"{original_number} has {count} digit(s)")

