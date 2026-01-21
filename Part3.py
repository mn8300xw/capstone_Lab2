class Student:
    def __init__(self, name, school_id, gpa):
        self.name = name
        self.school_id = school_id
        self.gpa = gpa

    def __str__(self):
        return f'Student name: {self.name}, School ID: {self.school_id}, GPA: {self.gpa}'

def main():
    # Create example Student objects
    student1 = Student("Alex", "A12345", 4.0)
    student2 = Student("Jordan", "B67890", 3.6)
    student3 = Student("Taylor", "C24680", 3.2)

    # Store students in a list
    students = [student1, student2, student3]

    # Print each student
    for student in students:
        print(student)


# Run the main function
if __name__ == "__main__":
    main()