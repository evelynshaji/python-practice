#a company has 5 employees.enter their salaries and calculate total salary expense
total=0
for i in range(1,6):
    salary=int(input("enter the salary"))
    total+=salary
print("total salary=",total)