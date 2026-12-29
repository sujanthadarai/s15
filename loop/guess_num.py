import random

num=random.randint(1,10)#4
user=0

# print(num==user) #True
while num != user:
    if num > user:
        print("your guess should more higher ")
    elif num<user:
        print("your guess should be less ")

else:
    print("correct guess ")
    