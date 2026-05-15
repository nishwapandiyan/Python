class Animal:
    def speak(self):
        print("This Animal will bite")

class Dog(Animal):
    def speak(self):
        print("This Animal bark")

ani = Animal()
ani.speak()

anim = Dog()
anim.speak()

================================================ Single Inheritance =====================================================

class Parent:
    def show_parent_info(self):
        print("This is parent class")

class Child(Parent):
    def show_child_info(self):
        print("This is Child class")

obj1 = Child()

obj1.show_parent_info()
obj1.show_child_info()

obj2 = Parent()

================================================== Multiple inheritance ===================================================

class Mother:
    def skills(self):
        print("Mother: Cooking and Cleaning")

class Father:
    def skills(self):
        print("Father: Driving and Painting")

class Child(Mother, Father):
    def skills(self):
        Mother.skills(self)
        Father.skills(self)
        print("Child: Drawing and Music")

obj = Child()
obj.skills()

====================================================== Multilevel inheritance ===============================================

class Grandfather:
    def House(self):
        print("Grandfather owns a House")

class Father(Grandfather):
    def Car(self):
        print("Father owns a car")

class son(Father):
    def Bike(self):
        print("Son owns a bike")

obj = son()

obj.House()
obj.Car()
obj.Bike()

======================================================= Hierarchial inheritance ===============================================

class Animal:
    def speak(self):
        print("This Animal Speaks")
class Cat(Animal):
    def speak(self):
        Animal.speak(self)
        print("Cat: Meow!")
class Dog(Animal):
    def speak(self):
        Animal.speak(self)
        print("Dog: Boww!")
class Cow(Animal):
    def speak(self):
        Animal.speak(self)
        print("Cow: Moooow!")


cat = Cat()
dog = Dog()
cow = Cow()

cat.speak()
dog.speak()
cow.speak()

============================================================= Super() ======================================================

class Animal:

    def __init__(self,name):
        self.name = name

    def speak(self):
        print(f"{self.name} Speaks")

class Cat(Animal):
    def speak(self):
        super().speak()
        print("Cat: Meow!")

class Dog(Animal):
    def speak(self):
        super().speak()
        print("Dog: Boww!")

class Cow(Animal):
    def speak(self):
        super().speak()
        print("Cow: Moooow!")


cat = Cat("Kitty")
dog = Dog("Tommy")
cow = Cow("Moos")

cat.speak()
dog.speak()
cow.speak()