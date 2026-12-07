f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
for i in f:
    data=i.rstrip('\n').split(',')
    occ=data[7]
        
    if occ=="Engineer":
        print(data[1])
