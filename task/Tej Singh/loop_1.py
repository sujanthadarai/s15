a = "my name Is Tej Singh Chaudhary"

capital = 0
lower = 0

for i in a:
    if i.isupper():
        capital += 1
    elif i.islower():
        lower += 1

print("Number of uppercase letters:", capital)
print("Number of lowercase letters:", lower)

