class employee():
    company='infosys'   #static variable
    def setvalue(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def printvalue(self):
        print(self.name,self.age,self.place,employee.company)
employee1=employee()
employee1.setvalue('evelyn',22,'tcr')
employee1.printvalue()
employee2=employee()
employee2.setvalue("najiya",23,"kozhikode")
employee2.printvalue()
