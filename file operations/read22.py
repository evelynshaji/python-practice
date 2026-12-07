f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
young=9999999
for i in f:
    data=i.rstrip('\n').split(',')
    age=int(data[3])
    if age<young:
        young=age
print("young age",young)