#inheritance ek class dusre class k priperty ko ingerit krte h
#animal-eat and sllep
class animal:
    def eat(self):
        print("eating")
class dog(animal):
    def bark(self):
        print("dog is barking")
class cat(animal):
    def meow(self):
        print("cat is meowing")
d=dog()
d.eat()
d.bark()
c=cat()
c.eat()
c.meow()