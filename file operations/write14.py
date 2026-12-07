students = {
    "Anu": 85,
    "Meera": 90,
    "John": 78,
    "Rahul": 92
}
f=open("student.txt","w")
for i in students:
    f.write(i + ":" + str(students[i])+'\n')
f.close()
f=open("student.txt","r")
for i in f:
    print(i.strip())