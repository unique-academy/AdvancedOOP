from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car started with key ignition.")

    def stop(self):
     print("Car stopped.")

class Bike(Vehicle):
    def start(self):
        print("Bike started with kick start.")

    def stop(self):
        print("Bike stopped.")

# Function that works with any Vehicle
def operate_vehicle(vehicle: Vehicle):
    vehicle.start()
    vehicle.stop()

# Testing
c = Car()
b = Bike()
operate_vehicle(c)
operate_vehicle(b)

b.start()
b.stop()
c.start()
c.stop()