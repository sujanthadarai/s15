# list : collection of data items(data structure) which is mutable(changeable), order and allow duplicate value
# list is represent by []

a=["sujan","ram","hari"]


# array : collection of similar data type 

# print(type(a))

# index 
# print(a[-1])

# slicing
# print(a[0:2])
# a[0]="rahul"
# a.append("manoj")
# print(a)

# a=["sujan","ram",2,4,1]
# a.insert(1,"Hari")
# a.remove("sujan")
# a.pop(1) #index
# del a 
# a.clear()

a=[3,4,1,5,2,6]
a.sort(reverse=True)
# a[::-1]
# b=sorted(a)
# print(b)
# print(a)

# a,b=1,2
# a,b=b,a
# print(a)
# print(b)

# a=[4,1,6,2,9,3,2,88]

# a="i want to learn"
# b=a.split()
# print(len(b))



# a=[1,2,3,4,5]
# # b=a #reference 
# b=a.copy() #copy

# a.append("sujan")
# print(a)
# print(b)


# nested list : one  inside another 

# ans=[1,2,3,["sujan","ram"]]

# print(ans[3][1][1])
# a=[1,2,3,4]
# a.append("sujan","ram")
# a.extend(["sujan","ram"])

# a=[3,4,1,5,6]
# b=list(reversed(a))
# print(a[::-1])
# a=input("Enter your sentence :") #1 2 3 4 5
# b=a.split() #["1","2","3"]
# print(b)


# op=["sujan","ram",[12,34,67]]
# print(op[2][-1])

# a=[1,2,3,4,5]

# print(sum(a))
# print(min(a))
# print(max(a))


a=["sujan","ram","hari"]
# "sujan ram hari"
op="".join(a)
print(op)
print(type(op))

