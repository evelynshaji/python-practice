lst1=[1,2,3,4,5,6,7,8,9,10]
# def square(num1):
#     return num1*num1
# lst=list(map(square,lst1))
lst=list(map(lambda x:x*x,lst1))
print(lst)

