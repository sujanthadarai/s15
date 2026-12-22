'''
Task:
Write a Python program that takes a sentence as input and give a new string with the words 
in reverse order, while maintaining each word's original form.

Input:  "Hello World! Python is awesome"
Output: "awesome is Python World! Hello"

Input:  "SingleWord"
Output: "SingleWord"

'''
a="my name is sujan" #sujan is name my
b=a.split()
b.reverse()
print(" ".join(b))
