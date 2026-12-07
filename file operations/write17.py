students = {
    "Anu": 85,
    "Meera": 45,
    "John": 65,
    "Rahul": 38,
    "Akhil": 90
}
f=open("result.txt", "w")
for i in students:
    f.write(i + ":" + str(students[i])+'\n')
f.close()
f=open("result.txt","r")
for i in f:
    data=i.rstrip('\n').split(':')
    mark=int(data[1])
    if mark>50:
        print(data[0])