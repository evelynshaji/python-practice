f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')

for i in f:
    data=i.rstrip('\n').split(',')
    country=data[6]
    if country=="India":
        print(data[1])