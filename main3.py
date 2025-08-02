class Person:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        self.name = input("What is your name: ")
        return self.name


class Student(Person):
    def __init__(self, name):
        super().__init__(name)
        self.math = 0
        self.english = 0
        self.cmpt = 0
        self.average = 0
        self.award = ""

    def get_scores(self):
        self.math = float(input("What is Math Score: "))
        self.english = float(input("What is English Score: "))
        self.cmpt = float(input("What is CMPT Score: "))

    def get_average(self):
        self.average = (self.math + self.english + self.cmpt) / 3

    def get_award(self):
        if self.average >= 90:
            self.award = "Scholarship"
        elif 80 <= self.average < 90:
            self.award = "Grant"
        else:
            self.award = "Self-Pay"

    def get_summary(self):
        return f"{self.name:<10} {self.math:<8} {self.english:<8} {self.cmpt:<8} {self.average:<9.2f} {self.award:<12}\n"

    def display(self):
        print(
            f"\n{'Name':<10} {'Math':<8} {'English':<8} {'CMPT':<8} {'Average':<9} {'Award':<12}")
        print(f"{self.name:<10} {self.math:<8} {self.english:<8} {self.cmpt:<8} {self.average:<9.2f} {self.award:<12}")


class Teacher(Person):
    def __init__(self, name, subject, rate):
        super().__init__(name)
        self.subject = subject
        self.rate = rate

    def get_subject(self):
        return f"{self.name} teaches {self.subject}"

    def get_rate(self):
        if self.rate == "Excellent":
            return "Excellent"
        elif self.rate == "Good":
            return "Good"
        else:
            return "Fire the Teacher"

    def get_summary(self):
        return f"Teacher: {self.name}, Subject: {self.subject}, Rating: {self.get_rate()}\n"

    def display(self):
        print(f"{self.get_subject()}, Performance: {self.get_rate()}")


class Parent(Person):
    def __init__(self, name):
        super().__init__(name)

    def give_present(self, student_average):
        if student_average >= 90:
            return "New Car"
        elif 80 <= student_average < 90:
            return "Bike"
        else:
            return "Study Harder"

    def get_summary(self, present):
        return f"Parent: {self.name}, Present: {present}\n"

    def display(self, present):
        print(f"{self.name} gives a present: {present}")


def main():
    student_name = input("Enter the student's name: ")
    student = Student(student_name)
    student.get_scores()
    student.get_average()
    student.get_award()
    student.display()

    subject_map = {"M": "Math", "E": "English", "C": "CMPT"}
    rating_map = {"E": "Excellent", "G": "Good", "P": "Poor"}

    teachers = []

    for i in range(3):
        print(f"\n--- Enter info for teacher {i+1} ---")
        teacher_name = input("Enter the teacher's name: ")

        while True:
            subject_input = input(
                "Enter subject (Math/M, English/E, CMPT/C): ").strip().capitalize()
            subject_key = subject_input[0].upper()
            subject = subject_map.get(subject_key)
            if subject:
                break
            else:
                print("Invalid subject. Try again.")

        while True:
            rate_input = input(
                "Rate the teacher (Excellent/E, Good/G, Poor/P): ").strip().capitalize()
            rate_key = rate_input[0].upper()
            rate = rating_map.get(rate_key)
            if rate:
                break
            else:
                print("Invalid rating. Try again.")

        teacher = Teacher(teacher_name, subject, rate)
        teachers.append(teacher)

    print("\n--- Teacher Information ---")
    for teacher in teachers:
        teacher.display()

    parent_name = input("\nEnter parent's name: ")
    parent = Parent(parent_name)
    present = parent.give_present(student.average)
    parent.display(present)

    with open("main3.txt", "w") as f:
        f.write(
            f"{'Name':<10} {'Math':<8} {'English':<8} {'CMPT':<8} {'Average':<9} {'Award':<12}\n")
        f.write(student.get_summary())
        f.write("\n--- Teacher Info ---\n")
        for teacher in teachers:
            f.write(teacher.get_summary())
        f.write("\n--- Parent Info ---\n")
        f.write(parent.get_summary(present))


if __name__ == "__main__":
    main()
