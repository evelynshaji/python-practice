f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
for i in f:
    data=i.rstrip('\n').split(',')
    age=int(data[3])
    occ=data[7]
    if age>40 and occ=="Pilot":
        print(data[1])