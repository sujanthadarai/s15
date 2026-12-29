'''
Convert a number into its reverse using a while loop. 
Do not use string slicing or any built-in reverse method.

1234 -> 4321

Expected Output
Enter a number: 1234
Reversed number: 4321
Hint: Use % 10 to extract the last digit, then build the reversed number 
by multiplying by 10.

'''

number = (int(input("Please enter a number: ")))
reversed_number = 0

while number > 0:
    last_digit = number % 10
    reversed_number = (reversed_number * 10) + last_digit
    number = number // 10

print("Reversed number:", reversed_number)