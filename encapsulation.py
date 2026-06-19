#class k andr h rht eh variabes and mathods 
#andar ka code dirrectly acess nhi kr skte h
class bank:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def showbalance(self):
        print(self.balance)

# access modifier
#1. public
class student:
    def __init__(self):
        self.name="kanika"
s1=student()
print(s1.name)

#2.protected variable

class student:
    def __init__(self):
        self.name="kanika"
s2=student()
print(s2._name)

#3.private
class student:
    def __init__(self):
        self.name="kanika"
s3=student()
print(s3.___name)

