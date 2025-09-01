# Base class: Animal
class Animal:
    def move(self):
        print("This animal moves somehow...")

# Subclass: Dog
class Dog(Animal):
    def move(self):
        print("The dog runs 🐕")

# Subclass: Fish
class Fish(Animal):
    def move(self):
        print("The fish swims 🐟")

# Subclass: Bird
class Bird(Animal):
    def move(self):
        print("The bird flies 🐦")


# Example usage
animals = [Dog(), Fish(), Bird()]

for animal in animals:
    animal.move()  # same method, different behavior → polymorphism
