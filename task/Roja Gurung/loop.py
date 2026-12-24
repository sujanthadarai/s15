# data = ["sudhan", "narmada", "rahul", "sujan","mohan","suman"]
# for i in data:
#     if i.startswith("s"):
#         print(i)

a = "my name IS Sujan Thadarai"
lower = 0
upper = 0
for i in a:
    if i.islower():
        lower +=1
    elif i.isupper():
        upper +=1

print(f"total lowercase : {lower}")
print(f"total uppercase : {upper}")



