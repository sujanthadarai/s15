data = ["sudhan","namrada","rahul","sujan","mohan","suman"]

#op = = ["sudhan","sujan","suman"]

op=[]

for i in data:
    if i.startswith("s"):
        op.append(i)
print(op)