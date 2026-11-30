#A Container Class is a class that contains objects of another class as its data members.
#In simple words, one class stores or manages objects of another class.


class address:

    def __init__(self,city,state):
       self.city=city
       self.state=state


class student:

    def __init__(self,name,address):
        self.name=name
        self.address=address


    def display(self):
        print("name:",self.name)
        print("city:",self.address.city)
        print("state:",self.address.state)


a1=address("latur","maharashtra")

s1=student("prashant",a1)

s1.display()