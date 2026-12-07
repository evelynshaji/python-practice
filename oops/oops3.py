class student():
    def setvalue(self,name,age,course,place,mark):
            self.name=name
            self.age=age
            self.course=course
            self.place=place
            self.mark=mark
    def printvalue(self):
          print(self.name,self.age,self.course,self.place,self.mark)
student1=student()
student1.setvalue('eeve',233,'datacsiece','tcr',45)
student1.printvalue()
student2=student()
student2.setvalue('amy','233','datacsiece','plkd','45')
student2.printvalue()
student3=student()
student3.setvalue('anamia','43','cse','plkd','45')
student3.printvalue()
