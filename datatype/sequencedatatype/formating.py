# formatting string

# name="sujan"
# age=99
# price=567.666

# result="my name is ",name,'my age is ',age
# print(result)
# 1.% string 

# print("my name is %s and is %i"%(name,age))

# 2.format
# print("my name is {} and age is {}".format(name,age))

# 3.f string
# result=f"my {name} is {name:.2s} and my age is {age} and price is {price:.2f}"
# print(result)


greeting ="good morning"
name="sujan"
address="pokhara"

# print(greeting , "softyatri")
# print("my name is ",name)

ans=f'''
   {greeting} softyatri
   my name is {name}

'''
# print(ans)

# print("some other code")
# print(ans)

# password ="hell"
# print("****")

password=input("Enter you password : ")
c=len(password)
pw="*"*c
# print(pw)
print(f"hide  password is : {pw}")


