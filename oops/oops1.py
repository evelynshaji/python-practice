class Student:
    def read(self): #function inside a class---> methord and self/argument-->instance keyword
        print("reading")
    def write(self):
        print("writing")
student1=Student()
student1.read()
student1.write()
student2=Student()
student2.read()
student3=Student()
student3.write()
