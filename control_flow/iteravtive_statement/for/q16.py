#a class has 5 students.take attendence(p,a)
#for each student and count the number of present students
present=0
for i in range(1,6):
    attendence=input("present or absent of student")
    if attendence=="present":
        present+=1
    
print("num of students present=",present)
