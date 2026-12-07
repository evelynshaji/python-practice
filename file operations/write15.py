employees = {
    101: "Anu",
    102: "Meera",
    103: "John",
    104: "Rahul"
}
f=open("employee.txt","w")
for i in employees:
    f.write(str(i) + ":" + str(employees[i])+'\n')
f.close()
f=open("employee.txt","r")
for i in f:
    print(i.strip())