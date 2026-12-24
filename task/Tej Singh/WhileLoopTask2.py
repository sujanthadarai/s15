#Continuously prompt the user for input. Exit the loop only when the user 
# types 'stop'.


ask_user = " "

while ask_user != "stop":

    ask_user = input("Enter something (or 'stop' to quit) : ")

    if ask_user != "stop":
        print("You enetered:", ask_user)

print("Program ended")