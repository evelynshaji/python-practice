students = {
    "Anu": 85,
    "Meera": 35,
    "John": 65,
    "Rahul": 28,
    "Akhil": 90
}
f=open("pass.txt","w")
f1=open("fail.txt","w")
for i in students:
    if students[i]>40:
        f.write(i+'\n')
    else:
        f1.write(i+'\n')
f.close()
f1.close()
f=open("pass.txt","r")
f1=open("fail.txt","r")
print("students passed:")
for i in f:
    print(i.rstrip('\n'))
print("students failed:")
for i in f1:
    print(i.rstrip('\n'))