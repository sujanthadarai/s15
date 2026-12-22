
import random

print("welcome to scissor , Papper , Rock Game ")
print('''
      ===================================
                     RULE
     ====================================
        Scissor beats Papper
        Papper beats Rock
        Rock beats scissor
  
        Remember : 
        s for scissor 
        R for Rock 
        P for paper
      ''')

user=input("Enter your valid choice ['S','R','P'] : ")
user=user.upper()
computer=random.choice(["S",'R','P'])

print(f"your choice is {user}")
print(f"computer choice is {computer}")

if (user=='S' and computer=='P') or (user == 'P' and computer=='R') or \
    (user=='R' and computer=='S'):
    print("you win")
elif user == computer:
    print("draw!!!")
elif user not in ["S","P",'R']:
    print("❌ wrong keyword ,please try again ")
else:
    print("computer won !!!")