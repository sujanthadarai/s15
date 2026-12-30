import random

guess=random.randint(1,10)
user=0
count=0

while guess != user:
    user=int(input("enter he number: "))
    if guess>user:
        print("higher value")
        
    elif guess<user:
        print("lower")
    count +=1    
else:
    print("correct guess",count)            