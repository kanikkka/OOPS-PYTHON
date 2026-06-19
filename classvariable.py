class student:
    college="cgc" #outside the constructor so its common for both the object
    def __init__(self,name):
        self.name=name
s1=student("kanika")
s2=student("kanu")

print(s1.college)
print(s2.college)
