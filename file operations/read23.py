f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
sum=0
count=0
for i in f:
    data=i.rstrip('\n').split(',')
    age=int(data[3])
    sum+=age
    count+=1
print("average=",sum/count)
