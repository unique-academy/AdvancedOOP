class DataProcessor:
    def process(self, data):
        try:
            if not isinstance(data, list):
                raise TypeError("Data must be a list.")

            if len(data) == 0:
                raise ValueError("Data list cannot be empty.")

            print("Processing data:", data)
            
        except TypeError as te:
            print("Type Error:", te)

        except ValueError as ve:
            print("Value Error:", ve)

# Testing
processor = DataProcessor()
processor.process([1, 2, 3])  # Normal
processor.process([])
processor.process("abc")
