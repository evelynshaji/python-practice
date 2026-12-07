f=open("C:\\Users\\evelyn\\Downloads\\data123 (1).txt",'r')
# for i in f:
#     print(i)

for i in f:
    data=i.rstrip('\n').split(',')
    age=int(data[3])
    if age>50:
        print(data)

