import random

print("Note: You have 3 chances")

num = random.randint(1, 10)
count = 3

while count > 0:
    user = int(input("enter your guess: "))
    if user == num:
        print("correct guess")
        break
    elif num > user:
        print("your guess should be higher")
    else:
        print("your guess should be lower")
    count -= 1
    print(f"{count} chances left")
else:
    print("You failed to guess. Try next time")