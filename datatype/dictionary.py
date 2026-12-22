'''
dictionary : collection of data items(data structure) that have key-value pair , which is mutable, order(3.7 version ) , donot allow duplicate key

'''
# a={
#     "name":"sujan",
#     "age":99
# }
# print(len(a))
# print(a)
# print(type(a))

# print(a["email"])
# print(a.get("age","data is not found"))

# print(a.keys())
# print(a.values())
# print(a.items())


a={
    "name":"sujan",
    "age":99,
    "address":"ktm"
}

# a["name"]="hari"
# a["email"]="sujan@gmail.com" #add 
# b={
#     # "age":100,
#     "phone":"9876543",
#     "address":"pokhara"
# }
# a.update(b)

# a.popitem()
# a.pop("name")
# del a["name"]

# print(a)
# nested dictionary : 

# results={
#     "roll no 1":{
#         "name":"sujan",
#         "marks":99
#         },
#     "roll no 2":{ 
#         "name":"rahul",
#         "marks":22},
    
# }
# results['roll no 2']["name"]="binita"
# print(results)

# a={
#     "name":"sujan",
#     "age":99,
#     "address":"ktm"
# }

# a.setdefault("email","sujan@gmail.com")
# print(a)

# a=["sujan","raju","rahul","ishwor"]

# result={}.fromkeys(a,"absent")
# result["ishwor"]="present"
# print(result)