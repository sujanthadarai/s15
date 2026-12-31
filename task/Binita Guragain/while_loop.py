# # # # Write a program to print numbers from 1 to 10 using a while loop.

# # # a=1

# # # while a<11:
# # #     print(a)
# # #     a +=1


# # # Continuously prompt the user for input. Exit the loop only when the user types 'stop'.

# # # user =""

# # # while True:
# # #     user=input("Enter the something: ")
# # #     if user=="stop":
# # #         print("program ended ")
# # #         break
# # #     print("you entered: ",user)


# # # Simulate a PIN verification system. The user gets exactly 3 attempts. Show an error message after each wrong
# # # attempt and lock the account when all attempts are exhausted.


# # pin="9988"
# # user=" "
# # count=3

# # while count>0:
# #     user=input("enter your pin code: ")
# #     if pin==user:
# #         print("correct pin")
# #         break
    
# #     count -=1
# #     print("wrong password")
# #     print(f" {count} attempts left")    
        
# # else:

# #     print("limit over,your account has been locked")        


# # # Given a number, calculate the sum of all its individual digits.

# # a=int(input("enter the number: "))
# # total=0

# # while a>0:
# #     num=a%10
# #     total=total +num
# #     a=a//10

    
    
# #     print("total sum is ",total)


# # Print all even numbers from 2 to 20 using a while loop.

# # a=2

# # while a<20:
# #          if a%2==0:
# #             print("even number",a)
# #          a +=1


# # Convert a number into its reverse using a while loop. Do not use string slicing or any built-in reverse method.

# # a=int(input("enter the number: "))
# # reverse=0

# # while a>0:

# #     digit=a%10
# #     reverse= reverse *10 + digit
# #     a=a//10

# # print("reversed number",reverse)

# # Find how many digits are in a given number. Do not convert the number to a string.

# # a=int(input("enter the number: "))
# # count=0

# # while a>0:
# #     number =a%10
# #     count +=1
# #     a=a//10
# # print("total digits",count)       


# # Given the list below, find the smallest and largest values without using min(), max(), or sort().

# # a = [8, 3, 5, 12, 5, 8, 9, 19]
# # largest=a[0]
# # smallest=a[0]
# # for i in a:
# #     if i>largest:
# #         largest=i
        
# #     if i in a:
# #         if i<smallest:
# #             smallest=i

       
# # print("smallest value",smallest) 

# # print("larest value",largest)           

# # Using a while loop and an index variable, print each character of the string below one by one.

# # a = "my name is sujan"
# # i = 0

# # while i < len(a):
# #     print(a[i])
# #     i += 1    


# # Multiplication Table using Nested Loops




# # A prime number is a number greater than 1 with no divisors other than 1 and itself. Write a program that finds all
# # # prime numbers between a given start and end.


# start = 10
# end = 20

# while start <= end:

#     if start <= 1:
#         print("Not prime")

#     else:
#         i = 2

#         while i < start:
#             if start % i == 0:
               
#                 break

#             i += 1

#         else:
#             print("Prime number:", start)

#     start += 1



# display a multiplication table for numbers 1 to 5 (each up to x10) using nested while loops.

i = 1

while i <= 5:

    print("Multiplication table of", i)

    j = 1

    while j <= 10:

        result=i*j
        print(result)

        j += 1

    i += 1