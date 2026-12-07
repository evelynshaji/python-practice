employees = {
    "Anu": 25000,
    "Meera": 30000,
    "John": 35000,
    "Rahul": 40000
}

f = open("salary.txt", "w")

for i in employees:
    f.write(i + ":" + str(employees[i]) + '\n')

f.close()

total = 0

f = open("salary.txt", "r")

for i in f:
    data = i.rstrip('\n').split(':')
    salary = int(data[1])
    total += salary

f.close()

print("Total Salary:", total)