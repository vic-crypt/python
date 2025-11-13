 # inheritance - process of a child class acquiring the members of the parent class(attributes and behaviours)

#super class/ parent class/Base class
class Animal:
    isMammal = True
    def sound(self):
        print("Animal is making a sound")

#child class/subclass/Derived class
class Duck(Animal): 
    hasFeathers = True
    def swim(self):
        print("Duck is swimming")

class Horse:
    isWild=True
    def movement(self):
        print("Horse is galloping")

#creating objects
a=Animal()
print()

d=Duck()

h=Horse()