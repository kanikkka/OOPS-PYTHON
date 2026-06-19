class student:
    def __init__(self,name):
        self.name=name #instance varable

s1=student("kanika") #both object have differnet value
s2=student("ram")

print(s1.name) #both have different name 
print(s2.name)