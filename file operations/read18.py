f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
count=0
for i in f:
    data=i.rstrip('\n').split(',')
    occ=data[7]
    if occ=="Doctor":
        count+=1
print("total number of doctors:",count)