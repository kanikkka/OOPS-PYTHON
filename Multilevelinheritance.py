class animal:
    def eat(self):
        print("eating")

class mammal(animal):
    def walk(self):
        print("walking")

class dog(mammal):
    def bark(self):
        print("barking")
    
d=dog()
d.eat()
d.walk()
d.bark()

#second example
class human:
    def basic(self):
        print("im person")

class boy(human):
    def study(self):
        print("im studing in school")

class girl(boy):
    def cook(boy):
        print("im a good cook ever")

g=girl()
g.basic()
g.boy()
g.girl()