'''
Binary data type : it is used to handle raw binary file (sequecce of byte),low level manipulation,

1.byte data type : squence of byte  in the range 0-256
immutable 

unit of data : bit -->0,1
byte --> 8 bit :0000000 --1111111
kb -->1024 byte
mb -->1024kb
gb,tb,pb,zb 

2. byte array : it is similar to byte data type 
mutable 

2.memory view

'''
# a=bytes([1,2,3,4,9])
# a[0]=100
# print(type(a))
# print(a)

# a=bytearray([1,2,3,4,9])
# a[0]=100
# print(type(a))
# print(a)

# a=b"Asujan"
# b=memoryview(a)
# print(b[0])
# print(type(b))

# boolean data type 
# is_work=True #1,0

# print(is_work)

a=None
print(type(a))