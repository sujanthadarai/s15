# data=["sudhan","namrada","rahul","sujan","suman"]
# op=[]
# for i in data:
#     if i.startswith("s"):
#         op.append(i)
# print(op)

a="my name Is SUJAN"
upper=0
lower=0
for i in a:
    if i.isupper():
        upper+=1
    else:
        lower+=1
print(f"total upper:{upper}") 
print(f"total lower:{lower}")           