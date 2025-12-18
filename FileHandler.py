class FileHandler:
    def read_file(self, filename):
        try:
            file = open(filename, 'r')

        except FileNotFoundError:
            print(f"Error: file {filename} not found")

        else:
            print("First line of the file: ", file.readline())

        finally:
            print("File operation completed")

handler = FileHandler()
handler.read_file("C:\Projects\oop\FileHandler.py")
handler.read_file("C:\Projects\oop\FileHandler.txt")