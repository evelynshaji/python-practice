f=open('fruits.txt','r')
f1=open('fruits_copy.txt','w')
for i in f:
    if i != "apple\n":
        f1.write(i)
          