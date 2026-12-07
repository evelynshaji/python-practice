l=[1,2,3,1,2,4,5,7]
f=open("data.txt",'w')
for i in l:
    f.write(str(i))
    f.write('\n')
f=open("data.txt","r")
l1=[]
for i in f:
    if i not in l1:
        l1.append(i.rstrip('\n'))
print(l1)
 