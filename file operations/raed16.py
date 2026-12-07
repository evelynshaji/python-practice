f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
for i in f:
    data=i.rstrip('\n').split(',')
    gender=data[4]
    if gender=="Female":
        print(data[1],data[3],data[7])