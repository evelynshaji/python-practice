lst=[1,2,3,4,5,6,7,8,9,10]
#find odd numbers...and their cube
#lst1=list(filter(lambda x:x%2!=0,lst))
lst1=list(map(lambda x:x**3,filter(lambda x:x%2!=0,lst)))
#lst2=list(map(lambda x:x**3,lst1))
print(lst1)