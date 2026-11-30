
class Student:

    # Constructor
    def __init__(self, roll_no, name, marks):

        self.roll_no = roll_no
        self.name = name
        self.__marks = marks

    # Getter
    def get_marks(self):
        return self.__marks

    # Setter with validation
    def set_marks(self, new_marks):

        if new_marks >= 0 and new_marks <= 100:

            self.__marks = new_marks
            print("Marks updated successfully")

        else:
            print("Invalid marks! Enter between 0 and 100")

    # Business Logic 1: Calculate percentage
    def calculate_percentage(self):

        return (self.__marks / 100) * 100

    # Business Logic 2: Calculate grade
    def calculate_grade(self):

        if self.__marks >= 90:
            return "A"

        elif self.__marks >= 75:
            return "B"

        elif self.__marks >= 60:
            return "C"

        elif self.__marks >= 40:
            return "D"

        else:
            return "Fail"

    # Display method
    def display(self):

        print("\n----- Student Details -----")
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.get_marks())
        print("Percentage:", self.calculate_percentage(), "%")
        print("Grade:", self.calculate_grade())


# Object creation
s1 = Student(101, "Prashant", 85)

# Display student details
s1.display()

# Update marks
print("\nUpdating Marks...")
s1.set_marks(95)

# Display updated details
s1.display()
