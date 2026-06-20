#constructor inheritance
class animal:
    def __init__(self):
        print("animal constructor")

class dog(animal):
    def bark(self):
        print("dog is barking")
d=dog()
d.bark()

#here only constructor of base class run on making object of child class

