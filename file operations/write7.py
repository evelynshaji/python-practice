l=[1,2,3,4,5,6,7,8,9,0]
f=open("students.txt",'w')
for i in l:
    f.write(str(i))
    f.write('\n')
f=open("students.txt","r")
sum=0
for i in f:
    sum+=int(i)
print(sum) 