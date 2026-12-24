# data = ["sudhan", "narmada", "rahul", "sujan","mohan","suman"]
# for i in data:
#     if i.startswith("s"):
#         print(i)

a = "my name is sujan thadarai"
lower_case = 0
upper_case = 0
for i in a:
    if a.islower():
        lower_case +=1
    elif a.isupper():
        upper_case +=1

print(f"total lowercase : {lower_case}")
print(f"total uppercase : {upper_case}")



