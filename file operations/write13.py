students = ["Anu", "Akhil", "Meera", "Rahul", "Sneha"]
f=open("students.txt",'w')
for i in students:
    f.write(i + '\n')
f.close()
f=open("students.txt",'a')
f.write("arun\n")
f.write("sneha\n")
f.write("paul\n")
f.close()
f = open("students.txt", "r")
for i in f:
    print(i.strip())
f.close()