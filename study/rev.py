# PEP 8 reference: https://python.org/dev/peps/pep-0008/

class Person:
    def __init__(self, first_name, last_name, gender, complexion):
        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.complexion = complexion

    def __str__(self):
        full_name = f"{self.first_name} {self.last_name}"
        return f"{full_name.title()} is a {self.gender} and {self.complexion}-complexioned person."


class StudentDetail:
    def __init__(self, department, grade, level):
        self.department = department
        self.grade = grade
        self.level = level

    def __str__(self):
        return (
            f"Formal School Details:\n"
            f"Department: {self.department}\n"
            f"Grade: {self.grade}\n"
            f"Level: {self.level}\n"
        )


class Student(Person, StudentDetail):
    def __init__(self, first_name, last_name, gender, complexion, department, grade, level):
        Person.__init__(self, first_name, last_name, gender, complexion)
        StudentDetail.__init__(self, department, grade, level)

    def __str__(self):
        return f"{Person.__str__(self)}\n{StudentDetail.__str__(self)}"


# Create an instance
new_student = Student("Mark", "Hush", "male", "dark", "CS", "4th", "400")

# Print full details
print(new_student)
