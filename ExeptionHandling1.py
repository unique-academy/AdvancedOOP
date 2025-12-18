import math


class Calculator:
    def divide (self, a, b):
        try:
            result = a / b
        except ZeroDivisionError:
            print("Error: Can not divide by zero")
        else:
            print(f"Division result: {result}")


    def square_root(self,x):
        try:
            if x < 0:
                raise ValueError ("Can not calculate square root of negatice number.")

            result = math.sqrt(x)

        except ValueError as ve:
            print("Error:", ve)

        else:
            print(f"Square root of {x} is {result}")

# Testing
calc = Calculator()
calc.divide(10, 2)
calc.divide(10, 0)
calc.square_root(16)  # Normal
calc.square_root(-4)  # Negative input