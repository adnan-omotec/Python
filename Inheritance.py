# Parent class
class Animal:
    def speak(self):
        print("Animal makes a sound")

# Child class (inherits from Animal)
class Dog(Animal):
    def bark(self):
        print("Dog barks")


# Using inheritance
d = Dog()
d.speak()   # from parent class
d.bark()    # from child class