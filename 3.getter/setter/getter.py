#Getter is a method used to read or retrieve private data.


# In Python, we use double underscores __ before a variable name to make it name-mangled.

# Example:
# class Student:    def __init__(self, marks):        self.__marks = marks



# Here:
# - self = current object.
# - __marks = private-style attribute.
# - We access it through methods instead of directly.


# syntax:

# def get_variable(self):
#     return self.__variable





class student:

    def __init__(self,marks):
        self.__marks=marks

    def get_marks(self):
        return self.__marks


s1=student(100)

#print(s1.__marks) gives error because you are trying to access a private variable __marks directly from outside the class.

print(s1.get_marks())