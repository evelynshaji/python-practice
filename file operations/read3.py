f=open('numbers','r')
l=[]
for i in f:
    l.append(int(i.rstrip('\n')))  #to cut from right side
print(l)





# rstrip----->to cut from right side 
# lstrip----->to cut from left side
# strip------>