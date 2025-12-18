class Employee:
    def set_salary(self, amount):
        if amount < 0:
            raise ValueError("Salary cannot be negative.")
        self.salary = amount
        print(f"Salary set to {self.salary}")

class Manager(Employee):
    pass

# Testing
mgr = Manager()
try:
    mgr.set_salary(5000)
    # Normal
    mgr.set_salary(-2000)  # Triggers exception
    
except ValueError as ve:
    print("Error:", ve)