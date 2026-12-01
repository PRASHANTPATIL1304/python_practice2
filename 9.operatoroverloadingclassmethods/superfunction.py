#super function access parent property

class Father:

    def __init__(self,name):
        self.name=name


    def display(self):
        print("father name:",self.name)


class son(Father):

    def __init__(self, name,age):
        super().__init__(name)
        self.age=age

    def display(self):
        super().display()
        print("son age :",self.age)


s1=son("Raj",22)

s1.display()