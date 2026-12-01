# A Container Class is a class that stores and manages multiple objects of another class.

class Student:

    def __init__(self,rollno,name):
        self.rollno=rollno
        self.name=name

    def display(self):
        print("rollno:",self.rollno)
        print("name:",self.name)


class Department:

    def __init__(self,dept_name):
        self.dept_name=dept_name
        self.student=[]


    def add_student(self,student):
        self.student.append(student)


    def display_students(self):
        print("department",self.dept_name)

        for student in self.student:
            student.display()


s1=Student(101,"prashant")
s2=Student(102,"ajay")
s3=Student(103,"vijay")

d1=Department("computer science")

d1.add_student(s1)

d1.display_students()
         
