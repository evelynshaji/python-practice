f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
for i in f:
    data=i.rstrip('\n').split(',')
    age=int(data[3])
    if 25<age<40:
        print(data)
    