from abc import ABC, abstractmethod

class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def get_role(self):
        pass

class Manager(Employee):
    def calculate_salary(self):
        return 9000

    def get_role(self):
        return "Manager"

class Developer(Employee):
    def calculate_salary(self):
        return 6000

    def get_role(self):
        return "Developer"

# Testing
employees = [Manager(), Developer()]
for emp in employees:
    print(f"Role: {emp.get_role()}, Salary: {emp.calculate_salary()}")