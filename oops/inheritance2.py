# class employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary
#     def printvalue(self):
#         print(self.name,self.salary)
# class manager(employee):
#     def department(self,dpt):
#         self.dpt=dpt
#     def printvalues(Self):
#         print(self.dpt)
# e1=employee("evelyn",30000)
# e1.printvalue()
# m1=manager()
# m1.printvalue()
# m1.department("finance")
# m1.printvalues()


class employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def printvalue(self):
        print(self.name,self.salary)


class manager(employee):
    def department(self,dpt):
        self.dpt=dpt

    def printvalues(self):
        print(self.dpt)


e1=employee("evelyn",30000)
e1.printvalue()

m1=manager("amy",50000)
m1.printvalue()

m1.department("finance")
m1.printvalues()