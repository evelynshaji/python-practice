#inheritance
class animal:
    def eat(self):
        print("animals can eat")
class dog(animal):
    def sound(self):
        print("dogs can bark")
dog1=dog()
dog1.eat()
dog1.sound()
