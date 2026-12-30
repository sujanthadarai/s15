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
                withdraw_amt=float(input("Enter your withdraw amount : Rs. ")) #30000
                if withdraw_amt>=balance:
                  print("insufficient balance,you can withdraw")
                
                
                
                elif withdraw_amt>25000:
                     print("you can not withdraw greater than 25000")

               
                                     
                
                else:
                    balance-=withdraw_amt
                    print(f"Rs. {withdraw_amt}Now remaining amount is Rs {balance}")
        
                    
                    break
            elif choice=='3':
                deposite_amt=float(input("Enter your deposite amount : Rs. "))
                if deposite_amt<=0:
                    print("you can not deposite amount in negative")
                
                else:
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

    #chnaged