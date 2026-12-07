numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
               11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
f=open("even.txt",'w')
f1=open("odd.txt",'w')
for i in numbers:
    if i%2==0:
        f.write(str(i)+'\n')
    else:
        f1.write(str(i)+'\n')
f.close()
f1.close()
f=open("even.txt",'r')
f1=open("odd.txt",'r')
for i in f:
    print(i.strip())
for i in f1:
    print(i.strip())