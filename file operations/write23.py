numbers = [10, 45, 23, 78, 56, 90, 34]
f = open("numbers.txt", "w")
for i in numbers:
    f.write(str(i)+'\n')
f.close()
f=open("numbers.txt","r")
largest=0
sec_largest=0
for i in f:
    num=int(i)
    if num>largest:
        sec_largest=largest
        largest=num
    elif sec_largest<num<largest:
        sec_largest=num
    else:
        pass
print(sec_largest)
