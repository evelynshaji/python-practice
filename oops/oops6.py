class bank():
    bank_name='icic'
    type='savings'
    def __init__(self,acc_num,name,age):
        self.acc_num=acc_num
        self.name=name
        self.age=age
    def printvalue(self):
        print(self.acc_num,self.name,self.age,bank.bank_name,bank.type)
a1=bank(1221234,'evelyn',12)
a1.printvalue()

a2=bank(364736437,"anu",89)
a2.printvalue()
