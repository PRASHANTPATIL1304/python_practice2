#operator overloading use operaator +,-,* on user defined objects


class Student:

    def __init__(self,marks):
        self.marks=marks


    def __add__(self, other):
        return self.marks+other.marks



s1=Student(70)
s2=Student(50)

result=s1+s2

print(result)
        