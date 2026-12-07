f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
high=0
for i in f:
    data=i.rstrip('\n').split(',')
    age=int(data[3])
    if age>high:
        high=age
print("highest age",high)