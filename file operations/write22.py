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
print("Original Student Details:")
print(f.read())
f.close()
students["Meera"] = 75
f = open("students.txt", "w")

for name in students:
    f.write(name + " : " + str(students[name]) + "\n")

f.close()


f = open("students.txt", "r")
print("Updated Student Details:")
print(f.read())
f.close()