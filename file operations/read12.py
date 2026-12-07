f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
for i in f:
    data=i.rstrip('\n').split(',')
    place=data[6]
    if place=="UK":
        print(data[1])