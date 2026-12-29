'''
Simulate a PIN verification system. The user gets exactly 3 attempts. Show an error 
message after each wrong
attempt and lock the account when all attempts are exhausted.
Expected Output
Enter your PIN: 0000
Wrong PIN. 2 attempt(s) left.
Enter your PIN: 1111
Wrong PIN. 1 attempt(s) left.
Enter your PIN: 1234
Access Granted! Welcome.
Hint: Use a counter variable and a break statement to exit early on success
'''

attempts = 0
#success = False

while attempts < 3:

    pin = input("Enter your PIN: ")

    if pin == "1234":
        print("Access Granted! Welcome.")
        #success = True
        break
    else:
        attempts += 1
        if attempts < 3:
            print(f"Wrong PIN. {3 - attempts} attempt(s) left.")
        else:
            print("Wrong PIN. No attempts left. Account locked.")