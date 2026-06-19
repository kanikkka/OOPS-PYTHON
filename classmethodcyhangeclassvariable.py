class student:
    college="cgc"

    @classmethod
    def change_college(cls,name):
        cls.college=name
student.change_college("iit")
print(student.college)
