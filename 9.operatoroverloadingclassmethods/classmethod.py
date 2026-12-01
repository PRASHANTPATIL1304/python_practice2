#A Class Method is a method that belongs to a class rather than a particular object.

class Student:

    college_name="imcc"

    @classmethod
    def display_college(cls):
        print("college_name",cls.college_name)   #must use  cls 


Student.display_college()
