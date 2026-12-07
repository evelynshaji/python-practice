f=open('number12','r')
l=[]
even_l=[]
odd_l=[]
for i in f:
    l.append(int(i))
    if int(i) %2==0:
        even_l.append(int(i))
    else:
        odd_l.append(int(i))
print("list:",l)
print("sum of list :",sum(l))
print("even list ",even_l)
print("sum of even list=",sum(even_l))
print("odd list",odd_l)
print("sum of odd list =",sum(odd_l))