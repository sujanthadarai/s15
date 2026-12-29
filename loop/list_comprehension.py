# list comprehenstion 
# avoid : nested loop ,multiple condition
# synatx [expression for i in something ]
# a=["sujan","ram","hari","manoj"]
# op=[]
# for i in a:
#     op.append(len(i))
    
# print(op)

# ans=[len(i) for i in a]
# print(ans)

# a=[2,6,1,10]

# 4,8,3,12
# op=[]
# for i in a:
#     op.append(i+2)
    
# print(op)

# syntax : [expression for i in something if condition]
a=["sujan","ram","hari","manoj","syam"]
# op=[]
# for i in a:
#     if i.startswith("s"):
#         op.append(i)
        
# print(op)

op=[i for i in a if i.startswith("s")]
print(op)