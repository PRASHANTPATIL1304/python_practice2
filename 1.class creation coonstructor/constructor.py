#create class with constructor 

class teacher :

    def __init__(self,rollno,name,marks):
        self.rollno=rollno
        self.name=name
        self.marks=marks


#create object 

s1=teacher(102,"prashant",75)        

s1.rollno=60

#display object 

print(s1.rollno)
print(s1.name)
print(s1.marks)

    