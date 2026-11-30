# Setter is a method used to update private data with validation.

# Syntax:

# def set_variable(self, value):
#     self.__variable = value



class student:

    def __init__(self,marks):
        self.__marks=marks

    def get_marks(self):
        return self.__marks

    def set_marks(self,new_marks):
         self.__marks=new_marks              #can not use return with =


s1=student(75)  #75

s1.set_marks(85)

print(s1.get_marks()) #85

