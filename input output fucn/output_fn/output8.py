#swap methord 1
num1=10
num2=5
print("before swapping:")
print("number 1 is",num1)
print("number 2 is",num2)
temp=num1
num1=num2
num2=temp
print("after swapping:")
print("number 1 is",num1)
print("number 2 is",num2)

#or methord 2

num1=10
num2=5
print("before swapping:")
print("number 1 is",num1)
print("number 2 is",num2)
num1,num2=num2,num1
print("after swapping:")
print("number 1 is",num1)
print("number 2 is",num2)

# methord 3
num1=10
num2=5
print("before swapping:")
print("number 1 is",num1)
print("number 2 is",num2)
num1=num1+num2  #15
num2=num1-num2  #15-5=10
num1=num1-num2  #15-10=5
print("after swapping:")
print("number 1 is",num1)
print("number 2 is",num2)
