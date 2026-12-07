l=["eve","hosi","piya","kia","tiya","yiya","liya","mia","eya"]
f=open("students.txt",'w')
for i in l:
    f.write(i)
    f.write('\n')
f=open("students.txt","r")
count=0
for i in f:
    count+=1
print(count)