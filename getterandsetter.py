class student:
    def __init__(self):
        self.__marks=90
    def get_marks(self):
        return self.__marks
    def set_marks(self,newmarks):
        self.__marks=newmarks
s1=student()
print(s1.get_marks())
s1.set_marks(99)
print(s1.get_marks())