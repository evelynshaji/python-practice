class car:
    def detail(self,brand,price):
        self.brand=brand
        self.price=price
    def printvalue(self):
        print(self.brand,self.price)
class drive(car):
    def print_detail(self):
        print(self.brand," is driving")
d1=drive()
d1.detail("bmw",1000000)
d1.printvalue()
d1.print_detail()
 