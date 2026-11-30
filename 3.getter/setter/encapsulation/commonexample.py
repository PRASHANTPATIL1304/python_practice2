
class Student:

    # Constructor
    def __init__(self, roll_no, name, marks):

        self.roll_no = roll_no
        self.name = name
        self.__marks = marks

    # Getter method
    def get_marks(self):

        return self.__marks

    # Setter method
    def set_marks(self, marks):

        if marks >= 0 and marks <= 100:

            self.__marks = marks
            print("Marks updated successfully")

        else:

            print("Invalid marks! Enter between 0 and 100")

    # Display method
    def display(self):

        print("----- Student Details -----")
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.get_marks())


# Object creation
s1 = Student(101, "Prashant", 85)

# Display details
s1.display()

# Getter
print("\nOld Marks:", s1.get_marks())

# Setter
s1.set_marks(95)

# Display updated marks
print("New Marks:", s1.get_marks())

# Invalid marks
s1.set_marks(150)
