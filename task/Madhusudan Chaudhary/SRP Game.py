""""
Game Development
scissor papper rock

"""

"""
=========================================
                     RULE         
=========================================
        Scissor beats Papper
        Papper beats Rock
        Rock beats scissor
  
        Remember : 
        s for scissor 
        R for Rock 
        P for paper
      ''')

"""
import random

user=input("enter your valid choice ['S','P','R']: ")
user=user.upper()
computer=random.choice(['S','P','R'])

print(f"Your choice is {user}")
print(f"computer choice is {computer}")

if (user=='S' and computer=='P') or (user=='P' and computer=='R') \
or (user=='R' and computer=='S'):
    print("you win !!!")
elif("user==computer"):
    print("Game Draw !!!")
elif" user not in"['S','P','R']:
    print("Please Try Again")
