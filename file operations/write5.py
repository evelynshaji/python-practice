f=open("C:\\Users\\evelyn\\Downloads\\dis_temp (1).txt",'r')
f1=open("temp_high","w")
d={}
for i in f:
    data=i.rstrip('\n').split(',')
    district=data[0]
    temp=int(data[1])
    for i in data:
        if district not in d:
            d[district]=int(temp)
        else:
            old=d[district]
            if int(temp)>old:
                d[district]=temp
for i in d:
    f1.write(i+":"+str(d[i])+"\n")



