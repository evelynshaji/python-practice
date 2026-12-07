items = ["Milk", "Bread", "Eggs", "Rice", "Apples"]
f=open("shopping.txt",'w')
for i in items:
    f.write(i)
    f.write('\n')
f.close()
f1=open("shopping.txt",'r')
for i in f1:
    print(i.strip())
f1.close()