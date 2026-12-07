f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
high=0
for i in f:
    data=i.rstrip('\n').split(',')
    age=int(data[3])
    palce=data[6]
    occ=data[7]
    if palce=="India" and age>30 and (occ=="Engineer" or occ=="Doctor"):
        print(data[1],data[2],data[3],data[6],data[7])