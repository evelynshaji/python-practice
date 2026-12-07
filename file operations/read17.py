f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
for i in f:
    data=i.rstrip('\n').split(',')
    place=data[5]
    if place=="Kochi":
        print(data[1])