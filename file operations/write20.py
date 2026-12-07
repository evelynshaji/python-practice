numbers = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55,
           60, 65, 70, 75, 80, 85, 90, 95, 100, 105]
f=open("even.txt","w")
f1=open("odd.txt","w")
for i in numbers:
    if i %2==0:
        f.write(str(i) + '\n')
    else:
        f1.write(str(i) + '\n')
f.close()
f1.close()
f=open("even.txt","r")
f1=open("odd.txt","r")
count_even=0
count_odd=0
for i in f:
    count_even+=1
for i in f1:
    count_odd+=1
print(count_even)
print(count_odd)