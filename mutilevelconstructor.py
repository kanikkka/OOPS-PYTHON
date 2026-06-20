class Animal:

    def __init__(self):
        print("Animal Constructor")


class Mammal(Animal):

    def __init__(self):
        super().__init__()
        print("Mammal Constructor")


class Dog(Mammal):

    def __init__(self):
        super().__init__()
        print("Dog Constructor")


d = Dog()