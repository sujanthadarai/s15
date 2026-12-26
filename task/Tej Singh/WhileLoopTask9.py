'''
Print String Character by Character Beginner
Using a while loop and an index variable, print each character of the 
string below one by one.
output = "my name is sujan"
Expected Output
my name is sujan
Hint: Use an index variable starting at 0 and access output[i] 
inside the loop.

'''

output = input("Please enter something: ")
character = 0

while character < len(output):
    print(output[character])
    character += 1
