class student:
    college="cgc"
    def __init__(self,name):
        self.name=name
s1=student("kanika")
s1.college="iit"

print(s1.college)
print(student.college)

#agar varibale ke age self h or wo common nhi h sb k liye toh wo instance varobale h 
#or agar woc ommon sb k liye or self  nhi use ho rha toh class variable h