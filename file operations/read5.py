f=open('sample','r')
d={}
for i in f:
    data=i.split(" ")  #automatically cnrts it into list
    
print(data)

for i in data:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
for i in d:
    print(i,":",d[i])

# for k,v in d.items():
#     print(k,":",v)
