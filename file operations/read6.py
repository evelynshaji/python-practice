f=open("C:\\Users\\evelyn\\Downloads\\data.txt",'r')
l=[]
for i in f:
    data=i.rstrip('\n').split(",")
    print(data)
    if data[2]=='21':
            print(data)
    if data[4]=='Kannur':
          print(data)


    

