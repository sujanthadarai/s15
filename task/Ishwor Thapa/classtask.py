data=["sudhan","ishwor","rahul","sujan","mohan","suman"]
op=[]
for i in data:
    if i[0] in "s":
        op.append(i)
print(op)


#2
a="my name Is Sujan Thadarai"
lower=0
upper=0

for i in a:
    if i.islower():
        lower+=1
    elif i.isupper():
        upper+=1
print(f"total lower is {lower} and total upper is {upper}")