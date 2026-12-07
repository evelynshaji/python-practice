low_limit=int(input("enter the lower limit"))
up_limit=int(input("enter the upper limit"))
sum_even=0
sum_odd=0
while low_limit<=up_limit:
    if low_limit%2==0:
            sum_even+=low_limit
    else:
          sum_odd+=low_limit
    low_limit+=1
print("sum od even numbers",sum_even)
print("sum of odd numbers",sum_odd)