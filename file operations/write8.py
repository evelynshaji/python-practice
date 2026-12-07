l=[1,2,3,4,5,6,7,8,9,0]
f=open("marks.txt",'w')
for i in l:
    f.write(str(i))
    f.write('\n')
f=open("students.txt","r")
high=0
low=999
for i in f:
    if int(i)>high:
        high=int(i)
    if int(i)<low:
        low=int(i)
print("highest=",high)
print("lowest=",low) 