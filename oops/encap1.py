#encapsulation

class student:
    def __init__(self,name,mark):
        self.name=name
        self.mark=mark

    def printvalues(self):
        print(self.name,self.mark)
student1=student("anna",45)
student1.printvalues()
