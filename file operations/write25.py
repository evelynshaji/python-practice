students = {
    "Anu": 85,
    "Meera": 45,
    "John": 65,
    "Rahul": 38,
    "Akhil": 90
}

f = open("students.txt", "w")

for name in students:
    f.write(name + " : " + str(students[name]) + "\n")

f.close()
f = open("students.txt", "r")

total = 0
count = 0

for i in f:
    data = i.strip().split(" : ")
    mark = int(data[1])

    total = total + mark
    count = count + 1

f.close()
average = total / count

print("Total Marks:", total)
print("Number of Students:", count)
print("Average Marks:", average)