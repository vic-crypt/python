class Dogs:
    def __init__ (self, name, breed, age):
        self.name=name
        self.breed=breed
        self.age=age

        #creating objects
dog1 = Dogs("Tito", "German Shepherd", 3)
print(dog1.name,dog1.breed, dog1.age)

dog2 = Dogs("Bob", "Chihuahua", 5)
print(dog2.name, dog2.breed, dog2.age)

dog3 = Dogs("Jane", "Siberian Husky", 4)
print(dog3.name, dog3.breed, dog3.age)