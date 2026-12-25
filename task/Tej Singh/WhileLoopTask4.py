'''

Given a number, calculate the sum of all its individual digits.
Expected Output
Enter a number: 1234
Sum of digits: 10
Hint: Use % 10 to extract the last digit and // 10 to remove it. 
Repeat until the number reaches 0.

'''

number = int(input("Enter a number: "))
sum_of_digits = 0 

while number > 0:
    digit = number % 10
    sum_of_digits += digit
    number //= 10
    
print("Sum of digits:", sum_of_digits)