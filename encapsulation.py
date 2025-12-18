class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age   #Testing privete variables
        print("Object created")

    def getAge(self):
        return self.__age

p1 = Person("John", 25)
print(p1.name)
print(p1.getAge())

