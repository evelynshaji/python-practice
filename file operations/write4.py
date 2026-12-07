f=open("C:\\Users\\evelyn\\Downloads\\customer.txt",'r')
f1=open("customer_copy","w")
d={}
for i in f:
    data=i.rstrip('\n').split(',')
    proffession=data[4]
    if proffession not in d:
        d[proffession]=1
    else:
        d[proffession]+=1
# for i in d:
#     f1.write(i + ":" + str(d[i] )+ "\n")


for k,v in d.items():
    res=k+":"+str(v)+"\n"
    f1.write(res) 
