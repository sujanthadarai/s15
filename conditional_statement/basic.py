'''
Conditional statement : it is used for decision making  from variable or result 

type 

if 
if else
elif
nested if

syntax :
if condition(true/false):
    code(message)
else:
    false_message
    
    

'''

# price=10

# if price>50:
#     print("i can go to coffee shop")
# else:
#     print("you cannot go to coffee shop")

# voting system :

# age=int(input("Enter your age : ")) #"30"

# if age>=18:
#     print("you can vote")
# else:
#     print("you cannot ...")


# short hand if statement 
# inline statement
# age=9
# # if age>=18:print("you can vote")
# # ternary opeartor --> ?:
# # 1,4,5,8
# print("you can vote") if age>=18 else print("you cannot")


# a="mom"
# "sujan"

# user="sujan"

# sujan == najus

# print(user)
# print(user[::-1])

# if user == user[::-1]:
#     print("yes it is palindrome")
# else:
#     print("no")
    
# elif

# nested if : one if inside another if
# print("welcome to bus ticket system : ")
# age=int(input("Enter your age : "))

# if age<12:
#     print("you are free to travel")
# elif age>12 and age<18:
#     print("you have to pay rs . 20")
# elif age>=18 and age<40:
#     if age==30:
#         print("lucky age you are free to travel")
#     else:
#         print("you have to pay Rs . 100")
# else:
#     print("you have to pay Rs .50")
    
import hello
print(hello.names)