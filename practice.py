# a=0
# b =  1
# while a <= 100:
#     print(a)
#     a= a + b
#     b = a + b

# n=int(input("Enter a number: "))
# if n%2==0:
#     print("Even")
# else:
#     print("Odd")  
# 
#   
# n = int(input("Enter a number: "))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# if count==2:
#     print("Prime")
# else:
#     print("Not Prime")

# n=0
# for i in range(1,11):
#     print(i)

# a=int(input("Enter a number: "))
# b=int(input("Enter a number: "))
# sum=a+b
# print("Sum is: ",sum)
def get_middle(lst):
    if not lst:
        return "Empty"
    return lst[len(lst) // 2]

get_middle([1, 2, 3])