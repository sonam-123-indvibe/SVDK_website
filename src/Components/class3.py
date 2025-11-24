class Student:
    def __init__(self,name,age,roll,):
#         __init__() is a special function in Python called a constructor.
# It runs automatically when an object of a class is created and initializes the object's attributes with values.
        self.name = name
        self.age = age
        self.roll = roll
    def play(self,game):
        print(f"{self.name} is playing {game}")
  

s1 = Student("Jaun",22,301)
s1.play("Football")
print(s1.name)