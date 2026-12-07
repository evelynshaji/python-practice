f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
d={}
for i in f:
    data=i.rstrip('\n').split(',')
    place=data[6]
    if place not in d:
        d[place]=1
    else:
        d[place]+=1
print(d)