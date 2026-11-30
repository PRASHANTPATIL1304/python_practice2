class student :

    def __init__(self,rollno,name,marks):
        self.rollno=rollno
        self.name=name
        self.marks=marks

    def display(self):
        print("name:",self.name)
        print(self.marks)
        print(self.rollno)

    def get_marks(self):
        return self.marks

    def update_marks(self,new_marks):
       return self.marks==new_marks

    def calculate_percentage(self):
         print( self.marks/100 * 100)


#object creation

s1=student(101,"prashant",75)

s1.display()

s1.get_marks()

s1.update_marks(85)




        