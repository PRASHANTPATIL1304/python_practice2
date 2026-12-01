class Animal:

    def eat(self):
        print("Animal eats food")


class Dog(Animal):

    def bark(self):
        print("Dog barks")


d1 = Dog()
d1.eat()
d1.bark()