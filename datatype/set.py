'''
set : it is collection of data items(data structure) which  is mutable ,unorder and donot allow duplicate value
'''
# a={"sujan",1,4,"ram",6,"ram","ram"}

# a.add("hari")
# a.update({"manoj",88})
# a.pop()
# a.remove("rahul")
# a.discard("rahul")
# a.clear()

a={1,2,3,4,5}
b={2,4,6,8}

# c=a.intersection(b)
# c=a.union(b)
# c=a.difference(b)
# c=b.difference(a) 
# c=a.symmetric_difference(b) 


# a.intersection_update(b)
# print(a)
# print(a)
# print(type(a))


# frozen set :immutable 
a=frozenset({1,2,3,4,5})
b={2,4,6,8}

# print(type(a))
b=a.intersection(b)
print(b)



old_emp={"manoj","sujan","pramod","hari","simran"}
new_emp={"sujan","suyog","hari","syam","pramod"}

# resign emp
# 