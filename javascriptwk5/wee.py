# Base class
class Vehicle:
    def move(self):
        print("This vehicle is moving")

# Child classes
class Car(Vehicle):
    def move(self):
        print("Driving ")

class Plane(Vehicle):
    def move(self):
        print("Flying ")

class Boat(Vehicle):
    def move(self):
        print("Sailing ")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling ")
