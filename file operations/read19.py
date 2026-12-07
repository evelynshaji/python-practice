f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
d={}
for i in f:
    data=i.rstrip('\n').split(',')
    occ=data[7]
    if occ not in d:
        d[occ]=1
    else:
        d[occ]+=1
print(d)