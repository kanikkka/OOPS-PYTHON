class Student:

    college = "CGC"

    @classmethod #represent current class
    def show_college(cls):
        print(cls.college)

Student.show_college()