#enter 10 numbers and count how many are even
count=0
for i in range(1,11):
    num=int(input("enter the number"))
    if num%2==0:
        count+=1
print("number of even numbers=",count)