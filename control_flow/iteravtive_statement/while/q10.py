#factorial

n=int(input("enter the number"))
i=n
fact=1
while i>=1:
    fact*=i
    i-=1
print(fact)


#or 
n=int(input("enter the number"))
i=1
fact=1
while i<=n:
    fact*=i
    i+=1
print(fact)

