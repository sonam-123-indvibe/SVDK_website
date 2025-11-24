# Class definition
class Student:
    # Constructor (attributes)
    def __init__(self, name, age, roll_no):
        self.name = name        # Attribute: name
        self.age = age          # Attribute: age
        self.roll_no = roll_no  # Attribute: roll number

    # Behavior 1
    def study(self):
        print(f"{self.name} is studying.")

    # Behavior 2
    def play(self, game):
        print(f"{self.name} is playing {game}.")

    # Behavior 3
    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Roll No: {self.roll_no}")

# Creating objects
s1 = Student("Arjun", 17, 103)
s2 = Student("Riya", 16, 104)

# Using behaviors
s1.study()
s1.play("Cricket")
s1.display_info()

s2.study()
s2.play("Football")
s2.display_info()
