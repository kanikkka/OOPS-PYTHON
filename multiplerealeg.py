class tyre:
    def cfs(self):
        print("we use cfs tyre")

class seat:
    def frontseat(self):
        print("sit on front seat")

class car(tyre,seat):
    pass

c=car()
c.cfs()
c.frontseat()
