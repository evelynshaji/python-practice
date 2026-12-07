 #count the num of digits
n=int(input("enter the number"))
digit=0
while n>0:
    num=n%10
    digit+=1
    n=n//10
print(digit)


#n=int(input("enter the number"))
#count=0
#while n!=0:
    #count+=1
    #n=n//10
#print(count)