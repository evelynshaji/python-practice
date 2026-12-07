#sum of even and odd numbers upto n
n=int(input("enter number"))
sum_even=0
sum_odd=0
for i in range(n+1):
    if i%2==0:
        sum_even+=i
    else:
        sum_odd+=i
print("sum of even numebrs=",sum_even)
print("sum of odd numbers=",sum_odd)