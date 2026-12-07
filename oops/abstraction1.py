from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car starts with a key")

class bike(Vehicle):
    def start(self):
        print("bike starts with self")


c1 = Car()
c1.start()

