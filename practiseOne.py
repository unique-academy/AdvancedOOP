# The first attempt in classes and object
class MyClass:
    x = 5

p1 = MyClass()
print(p1.x)

# Second test in classes and object is using __init()__ wich is used to assign values
# to the object when the class is instanciated

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

objectOne = Person("Tajir", 30)

print("********* GOING TO PRINT THE CONTENTS FROM Person CLASS *********")
print("The name of the person one is: ",objectOne.name, end="")
print(" Having ",objectOne.age, "years old")

# THE MATHEMATICAL CLASS START HERE
class Calculator:
    def add (self, a, b):
        return a + b

    def multply(self, a, b):
        return a * b

    def subtract(self, a, b):
        return a - b


myCalculator = Calculator()
print("\n\n ******PRINTING VALUES FROM CALCULATOR**********\n")

print("adding 5 and 6 the answer is: ",myCalculator.add(5, 6))
print("multiplying 5 and 6 the answer is: ",myCalculator.multply(5, 6))
print("Subtracting 5 and 6 the answer is: ",myCalculator.subtract(5, 6))

# SONG MANAGEMENT CLASS
class Playlist:
  def __init__(self, name):
    self.name = name
    self.songs = []

  def add_song(self, song):
    self.songs.append(song)
    print(f"Added: {song}")

  def remove_song(self, song):
    if song in self.songs:
      self.songs.remove(song)
      print(f"Removed: {song}")

  def show_songs(self):
    print(f"Playlist '{self.name}':")
    for song in self.songs:
      print(f"- {song}")

print("\n\n *********** SONG CLASS GOING TO BE PRINTED ************ \n\n")

my_playlist = Playlist("Favorites")
my_playlist.add_song("Bohemian Rhapsody")
my_playlist.add_song("Stairway to Heaven")
my_playlist.show_songs()