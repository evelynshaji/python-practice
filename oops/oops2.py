class person():
    def setvalue(self,fname,age,location):
        self.fname=fname  #--------------->converting variable to instance variable
        self.age=age   #--------------->converting variable to instance variable
        self.location=location   #--------------->converting variable to instance variable
    def printvalue(self):
        print(self.fname,self.age,self.location)
person1=person()
person1.setvalue('evelyn','22','thrissur')
person1.printvalue()
person2=person()
person2.setvalue('amy','22','kozhikode')
person2.printvalue()
person1.setvalue("iii","23","ranchi")
person1.printvalue()