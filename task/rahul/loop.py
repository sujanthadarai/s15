# data=["sudhan","namrada","rahul","sujan","suman"]
# op=[]
# for i in data:
#     if i.startswith("s"):
#         op.append(i)
# # print(op)

# a="my name Is SUJAN"
# upper=0
# lower=0
# for i in a:
#     if i.isupper():
#         upper+=1
#     else:
#         lower+=1
# print(f"total upper:{upper}") 
# print(f"total lower:{lower}")           
# a=["sujan","rahul","binita","maoj","sudhan"]
# for i in a:
#     if i.startswith("s"):
#         continue
#     print(i)    
# a=[2,4,6,7]
# ans=[i+2 for i in a]
# print(ans)
# loop/while.py
# +15
# -15
# Lines changed: 15 additions & 15 deletions
# Original file line number	Diff line number	Diff line change
# @@ -50,18 +50,18 @@


# guess game 
# password="sujan"
# guess =""
# count=3 #0
# while count>0:
#     guess=input("enter your password : ") #sfd
#     if password ==guess:
#         print("your password correct , welcome to softyatri")
#         break
#     count-=1 #2
#     print("wrong password ")
#     print(f"{count} attempt left")
# else:
#     print("limit is over  . your account is blocked , contact admin  ") 
# password="rahulreigns"
# count=3
# while count>0:
#     guess=input("enter your guess password:")
#     if guess==password:
#         print("login sucessfully")
#         break
#     count-=1
#     print("incoreect password")
#     print(f"{count}:attempt left")
# else:
#     print("limit is over")    
# secret=55
# count=3
# while count>0:
#     guess=int(input("guess the number please:"))
#     if guess==secret:
#         print("correct guess!")
#         break
    
#     elif guess>secret:
#         count -=1
#         print("too high!try again")
#         print(f"{count} attempt left")
#     else:
#         print("too low!try again") 
#         print(f"{count} attempts left :")       
#     if count== 0 and guess !=secret:
#         print("you lost")    

# secret=22
# count=3
# while count>0:
#     guess=int(input("entter the number:"))
#     if guess==secret:
#         print("correct guess:")
#         break
#     elif guess>secret:
#         count-=1
#         print("too high,try again")
        
#         print(f"{count} attempt left:")
#     else:
#         count-=1
#         print("too low ,try again")
#         print(f"{count} attemots left")
#     if count==0 and guess!=secret:
        # print("you lost")    
# @@ -0,0 +1,64 @@
'''
ATM : 
balance=33333.33
pin code 

user pin code 
atm menu :
1.balance check
2.withdraw fund
3.deposite fund
4.exit

'''
balance=50000.0
pin=1234
print("welcome to Nabil ATM🔐 🏧")

print("please insert ATM card 🪪")

print("processing .......")

attemp=3

while attemp>0:
    user=int(input("Enter your four digit pin code : "))

    if user==pin:
        while True:
            print(''' 
                ==============ATM  MENU=================
                1. Balance Enquiry 
                2.Withdraw Funds
                3.Deposite Funds
                4.Exit
                ==========================================
                ''')
            choice =input("Enter your valid choice[1-4] : ")
            if choice=="1":
                print(f"Your Total Banance is Rs {balance}")
                break
            elif choice=='2':
                withdraw_amt=float(input("enetr your withdraw amount"))
            
                if withdraw_amt>25000:
                    print("you cannot withdraw more than rs 25000")
                    break
                elif withdraw_amt<balance:
                    balance-=withdraw_amt
                    print(f"Rs. {withdraw_amt} debit from your account. Now remaining amount is Rs {balance}")
                    break
                
                else:
                    print("insufficent balance:")    
                    break
            elif choice=='3':
                deposite_amt=float(input("Enter your deposite amount : Rs. "))
                balance+=deposite_amt
                print(f"Rs. {deposite_amt} credit on your account. Now remaining amount is Rs {balance}")
                break
            elif choice=='4':
                print(f"Thank your visiting us , have a good day !!!")
                break
            else:
                print(f"Invalid Choice , Please try again....") 
            
    else:
        print("❌ pin code , please try again later!!!!!")
        attemp-=1
        print(f"{attemp} attemp left ")
        
 
else:
    print("too many attemp , your account has beed blocked, contact admin")



              
