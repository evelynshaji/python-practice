employees = {
    "Anu": 25000,
    "Meera": 35000,
    "John": 45000,
    "Rahul": 28000,
    "Akhil": 50000
}
f = open("employees.txt", "w")
for name in employees:
    f.write(name + " : " + str(employees[name]) + "\n")
f.close()
f=open("employees.txt",'r')
for i in f:
    data=i.split(":")
    if int(data[1])>30000:
        print(data[0])