class father:
    def show(self):
        print("caring")

class mother:

    def show(self):
        print("helping")

class child(father,mother):
    pass

c=child()
c.show()