
# def show(n):
    
#     for i in range(1,11):
#         print(n,"x",i,"=",i*n)

# show(4)      



# show(6)


# def reactangle(l,w):
#     return l*w

# area=reactangle(2,3)
# print(area)


op =0 

def show():
    global op
    a=[1,2,3,4,5]
    for i in a:
     op=op+i
     
    print(op) 
    op+=1        
show()
