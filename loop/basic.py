'''
variable : container
data type : classification of data
type conversion : convert
operator : operation
conditional statement : decision
loop : repeat 



loop : it is used repeat the instruction of code
it is programming structure that repeat block code multiple time until some condition match or no . of iteration


type of loop : 
1.for loop   :
--> it is used for predetermine number (known )
--> use for sequence traversal(str,list,tuple ,range,dict,set)

syntax :

for item in something:
    block of code 

2.while loop :
'''

# class_room=["ram","hari","manoj","rahul","madhusudhan"]

# for i in class_room:
#     print("welcome",i)

# class_room={"ram","hari","manoj","rahul","madhusudhan"}

# for i in class_room:
#     print("welcome",i)
            
            
# a={
#     "name":"sujan",
#     "age":99
# }

# for i,j in a.items():
#     print(i,j)


# range(start,end,step)

# for i in range(5,51,5): #2,4,6,8,10
#     print(i)

# for i in range(10):
#     print("binita",i)
'''

2 x 1 =2
2 x 2 =4
2 x 3 =6
2 x 4 =8
2 x 5 =10
2 x 6 =12
2 x 7 =14
2 x 8 =16
2 x 9 =18
2 x 10 =20

 '''
# num=int(input("Enter your multiplication number : "))

# for i in range(1,11):
#     # print(num,"x",i,"=",num*i)
#     print(f"{num} x {i} = {num*i}")


# nested loop
# names=["sujan","ram","rahul"]

# for i in names:
#     print(i) #sujan
#     for j in i:
#         print(j) #s
#                  #u
#                  #j
#                  #a
#                  #n

a=[3,5,1,2,6]
b=[2,4,6,8,10]

for i in a:
    for j in b:
        if i==j:
            print(i)