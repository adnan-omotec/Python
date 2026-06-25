class Cat:
    def speak(self):
        print("Cat says Meow")

class Dog:
    def speak(self):
        print("Dog says Bark")

# Using polymorphism
animals = [Cat(), Dog()]

for a in animals:
    a.speak()

# class Cat:
#     def speak(self):
#         print("Cat says Meow")

# class Dog:
#     def speak(self):    
#         print("Dog says Bark")