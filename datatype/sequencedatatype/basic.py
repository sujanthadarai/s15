# '''
# sequence data type : collection of data item in organize order(index)

# string : sequence of character  which is enclosed with single quote, double or  triple


# # string 
# # list 
# # tuple
# # range

# # index
# # slicing
# # repetition
# # concatination

# '''

# # name='he said , "i want to learn django" '
# # name="what's up"
# # name="""hi softyatri,
# #   i want to learn django"""

# # print(type(name))
# # print(name)

# # input()  -->it is an inbuilt function which is used accept value(keyword) from user
# name=input("Enter your name ")
# age=input("enter your age :")

# print("my name is ",name)
# print(age)

# print(type(name))
# print(type(age)) 

# '''
# Namaste , softyatri
# my name is sujan 
# i m from pkr

# '''


# index : the way of access element by thier position 
# syntax : variable_name[position]
# a="my name is sujan"  #01234

# slicing : the way of access part of element (string)
# sytanx : variable_name[start:end:step]
# print(a[14])
# print(a[-2])

# name
# eman
# print(a[3:7:1])
# print(a[3:7:2]) #nm
# print(a[6:2:-1])
# print(a[3:])
# print(a[:4])
# print(a[::])
# print(a[::-1])


# sjn
# eman my

# a="my name is sujan" 
# print(a.startswith("my"))
# print(a.endswith(""))
# print(a.center(70,"*"))
# print(len(a))

#string method (45+):
# print(a.upper())
# print(a.lower())
# print(a.swapcase())
# print(a.capitalize())
# print(a.title())
# print(a.casefold())
# print(a.replace("Rahul","hello"))
# print(a.count("rahul"))


# sentence='''
# Python is a high-level, interpreted programming language created by Guido van Rossum and first released in 1991. Known Python for its clean, English-like Python syntax and readability, it allows developers to write clear, logical code for both small scripts and large-scale applications. Because it supports multiple programming styles—including object-oriented and functional programming—and comes with an extensive standard library, Python has become one of the most popular languages in the world for web development, data analysis, artificial intelligence, and
# '''
# word=input("Enter your word to count : ").lower() #data
# print(sentence.lower().count(word))


# split , strip  -->to clean data 
# a="my name is sujan"
# gmail="sujanthadarai710@gmail.com"
# print(a.split())
# print(a.split("a"))

# print(gmail.split("@"))

# strip
# username="!!!!welcome!!!!"
# # print(username.strip("!"))
# print(username.rstrip("!"))
# print(username.lstrip("!"))


# removesuffix, prefix
# domain=input("Enter your domain name : ")  #www.ram.com

# print(domain.lstrip("w.").rstrip(".com"))
# print(domain.removeprefix("www.").removesuffix(".com"))








# range : 
# syntax : range(start,end,step)
a=range(1,11,2) #1,3,5 ....9
print(type(a))
print(a[1])

