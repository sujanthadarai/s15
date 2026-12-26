'''
Multiplication Table using Nested Loops Intermediate

Display a multiplication table for numbers 1 to 5 (each up to x10) 
using nested while loops.

Expected Output
1 x 1 = 1 1 x 2 = 2 ... 1 x 10 = 10
2 x 1 = 2 2 x 2 = 4 ... 2 x 10 = 20
...
Hint: The outer loop controls which table is printed; the inner loop 
runs from 1 to 10.

'''

number = 1

while number <= 5:
    multiplier = 1
    while multiplier <= 10:
        print(f"{number} x {multiplier} = {number * multiplier}")
        print("                                       ")
        multiplier += 1
    number += 1 