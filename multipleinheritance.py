class father:
    def money(self):
        print("father give money")

class mother:
    def care(self):
        print("mother helps")

class children(father,mother):
    pass


c=children()
c.money()
c.care()