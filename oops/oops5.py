class employee():
    def __init__(self,fname,age,place):  #constructor
        self.fname=fname
        self.age=age
        self.place=place
    def printvalue(self):
        print(self.fname,self.age,self.place)
employee1=employee("anna",'34',"tcr") #can assign values directly to obj while using constructor
employee1.printvalue()
employee2=employee("eve",45,"singapore")
employee2.printvalue()