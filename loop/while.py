# '''
# while : run until some condition is true


# '''

# # a=0 #initial point 5

# # while a<5: #stop condition
# #     print("hello softyatri",a)
# #     a+=1 #step 


# '''
# for loop:
# 1.number of iteration known
# 2.lower risk
# 3.list,range
# 4.performance is fast as compare


# while loop 
# 1.unknown
# 2.high risk of infinite
# user case : real time , user input
# slow


# '''

# import time

# start1=time.time()
# for i in range(1000000):
#     pass

# end1=time.time()

# print("for loop time is ",end1-start1)

# start2=time.time()
# a=0
# while a<1000000:
#     a+=1

# end2=time.time()

# print("while loop time ",end2-start2)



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