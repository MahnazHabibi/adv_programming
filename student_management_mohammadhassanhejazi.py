"""
سید محمد حسن حجازی
Student Management System
Project 1: Student records and grades
"""


import numpy as np


class Student:
    """Base class for a student."""

    MIN_GRADE = 0
    MAX_GRADE = 20

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = str(student_id)
        self.grades = {}

    def add_grade(self, subject, grade):
        """Add a grade after validating the subject and grade."""
        subject = subject.strip()

        if not subject:
            raise ValueError("Name dars nemitavanad khali bashad.")

        if subject in self.grades:
            raise ValueError("Baraye in dars ghablan nomre sabt shode ast.")

        try:
            grade = float(grade)
        except (TypeError, ValueError):
            raise ValueError("Nomre bayad adad bashad.")

        if not self.MIN_GRADE <= grade <= self.MAX_GRADE:
            raise ValueError("Nomre bayad beyn 0 ta 20 bashad.")

        self.grades[subject] = grade

    def calculate_average(self):
        """Calculate the student's average grade."""
        if not self.grades:
            return 0.0

        return sum(self.grades.values()) / len(self.grades)

    def display_info(self):
        """Display student details and grades."""
        print("\n" + "-" * 45)
        print("ETELAAT DANESHJOO")
        print("-" * 45)
        print(f"Name: {self.name}")
        print(f"Student ID: {self.student_id}")

        if self.grades:
            print("Nomreha:")
            for subject, grade in self.grades.items():
                print(f"  {subject}: {grade:.2f}")
            print(f"Average: {self.calculate_average():.2f}")
        else:
            print("Hanooz nomrei sabt nashode ast.")

        print("-" * 45)


class GraduateStudent(Student):
    """Graduate student class inherited from Student."""

    def __init__(self, name, student_id, degree_level):
        super().__init__(name, student_id)
        self.degree_level = degree_level

    def display_info(self):
        """Override display_info to include the degree level."""
        print("\n" + "-" * 45)
        print("ETELAAT DANESHJOOYE TAKHSILAT TAKMILI")
        print("-" * 45)
        print(f"Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Degree level: {self.degree_level}")

        if self.grades:
            print("Nomreha:")
            for subject, grade in self.grades.items():
                print(f"  {subject}: {grade:.2f}")
            print(f"Average: {self.calculate_average():.2f}")
        else:
            print("Hanooz nomrei sabt nashode ast.")

        print("-" * 45)


class StudentManagementSystem:
    """Manage all students in a dictionary."""

    def __init__(self):
        # Student ID is the key and the Student object is the value.
        self.students = {}

    def add_student(self, student):
        """Add a student if the student ID is unique."""
        if student.student_id in self.students:
            raise ValueError("In shomare daneshjooyi ghablan sabt shode ast.")

        self.students[student.student_id] = student

    def find_student(self, student_id):
        """Find a student by student ID."""
        return self.students.get(str(student_id))

    def remove_student(self, student_id):
        """Remove a student from the dictionary."""
        student_id = str(student_id)

        if student_id not in self.students:
            raise KeyError("Daneshjoo ba in shomare peyda nashod.")

        del self.students[student_id]

    def display_all_students(self):
        """Display all registered students."""
        if not self.students:
            print("\nHanooz hich daneshjooyi sabt nashode ast.")
            return

        print("\n========== FEHREST DANESHJOOYAN ==========")
        for student in self.students.values():
            print(
                f"Name: {student.name} | "
                f"Student ID: {student.student_id} | "
                f"Average: {student.calculate_average():.2f}"
            )
        print("==========================================")

    def display_grade_statistics(self, student_id):
        """Calculate grade statistics with NumPy."""
        student = self.find_student(student_id)

        if student is None:
            raise KeyError("Daneshjoo ba in shomare peyda nashod.")

        if not student.grades:
            print("Baraye in daneshjoo hanooz nomrei sabt nashode ast.")
            return

        grades_array = np.array(list(student.grades.values()), dtype=float)

        print("\n========== AMARE NOMREHA ==========")
        print(f"Miyangin nomreha: {np.mean(grades_array):.2f}")
        print(f"Bishtarin nomre: {np.max(grades_array):.2f}")
        print(f"Kamtarin nomre: {np.min(grades_array):.2f}")
        print("===================================")


def get_non_empty_input(message):
    """Read text input and reject empty values."""
    while True:
        value = input(message).strip()
        if value:
            return value
        print("In bakhsh nemitavanad khali bashad.")


def show_menu():
    """Display the main menu."""
    print("\n" + "=" * 48)
    print("       SYSTEM MODIRIYAT DANESHJOOYAN")
    print("=" * 48)
    print("1. Sabt daneshjooye jadid")
    print("2. Sabt nomre baraye daneshjoo")
    print("3. Jostojo va namayesh etelaat daneshjoo")
    print("4. Namayesh fehrest hame daneshjooyan")
    print("5. Namayesh amare nomreha ba NumPy")
    print("6. Hazf daneshjoo")
    print("0. Khorooj")
    print("=" * 48)


def main():
    """Main program loop."""
    system = StudentManagementSystem()

    while True:
        show_menu()
        choice = input("Lotfan gozine morede nazar ra entekhab konid: ").strip()

        try:
            if choice == "1":
                print("\n--- SABT DANESHJOO ---")
                name = get_non_empty_input("Name daneshjoo: ")
                student_id = get_non_empty_input("Shomare daneshjooyi: ")

                student_type = input(
                    "Noe daneshjoo (1: adi, 2: tahsilat takmili): "
                ).strip()

                if student_type == "1":
                    student = Student(name, student_id)
                elif student_type == "2":
                    degree_level = get_non_empty_input(
                        "Maghta (Karshenasi Arshad / Doktora): "
                    )
                    student = GraduateStudent(
                        name, student_id, degree_level
                    )
                else:
                    print("Noe daneshjoo namotabar ast.")
                    continue

                system.add_student(student)
                print("Daneshjoo ba movafaghiyat sabt shod.")

            elif choice == "2":
                print("\n--- SABT NOMRE ---")
                student_id = get_non_empty_input("Shomare daneshjooyi: ")
                student = system.find_student(student_id)

                if student is None:
                    print("Daneshjoo ba in shomare peyda nashod.")
                    continue

                subject = get_non_empty_input("Name dars: ")
                grade_text = input("Nomre (0 ta 20): ").strip()
                student.add_grade(subject, grade_text)
                print("Nomre ba movafaghiyat sabt shod.")

            elif choice == "3":
                student_id = get_non_empty_input("Shomare daneshjooyi: ")
                student = system.find_student(student_id)

                if student is None:
                    print("Daneshjoo ba in shomare peyda nashod.")
                else:
                    student.display_info()

            elif choice == "4":
                system.display_all_students()

            elif choice == "5":
                student_id = get_non_empty_input("Shomare daneshjooyi: ")
                system.display_grade_statistics(student_id)

            elif choice == "6":
                student_id = get_non_empty_input(
                    "Shomare daneshjooyi baraye hazf: "
                )
                system.remove_student(student_id)
                print("Daneshjoo ba movafaghiyat hazf shod.")

            elif choice == "0":
                print("Barname ba movafaghiyat khateme yaft. Khodahafez!")
                break

            else:
                print("Gozine namotabar ast. Dobare talash konid.")

        except (ValueError, KeyError) as error:
            print(f"KHATA: {error}")
        except Exception as error:
            print(f"KHATAYE Pishbini Nashode: {error}")


if __name__ == "__main__":
    main()
