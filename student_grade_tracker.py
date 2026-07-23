import numpy as np
import pandas as pd
import os

class Student():
    def __init__(self,name):
        self.name = name
        self.grades = [ ]

    def add_grade(self,subject,score):
        self.grades.append({"subject":subject,"score":score})

    def get_scores(self):
        return np.array([g["score"] for g in self.grades])

    def average(self):
        average = np.mean(self.get_scores())
        return average

    def highest(self):
        highest = np.max(self.get_scores())
        return highest

    def lowest(self):
        lowest = np.min(self.get_scores())
        return lowest


class GradeTracker():
    def __init__(self):
        self.students = [ ]

    def add_student(self,name):
        self.students.append(Student(name))

    def find_student(self,name):
        for student in self.students:
            if student.name == name:
                return student

    def class_average(self):
        averages = np.array([student.average() for student in self.students])
        return np.mean(averages)

    def top_student(self):
        return max(self.students, key=lambda s : s.average())

    def failing_students(self, pass_mark=50):
        return [student for student in self.students if student.average() < pass_mark]

    def save_to_csv(self,filename = 'grades.csv'):
        rows = []
        for student in self.students:
            for grade in student.grades:
                rows.append({"name":student.name,"subject":grade['subject'],"score":grade['score']})
        df = pd.DataFrame(rows)
        df.to_csv(filename,index=False)
        print(f"{filename} saved succesfully! ")

    def load_from_csv(self,filename='grades.csv'):
        if not os.path.exists(filename):
            print("File not found")
            return 
        df = pd.read_csv(filename)
        for index,row in df.iterrows():
            # print(row["name"], row["subject"], row["score"])
            student = self.find_student(row['name'])
            if student is None:
                self.add_student(row["name"])
                student = self.find_student(row["name"])
            student.add_grade(row["subject"], row["score"])




def main():
    tracker = GradeTracker()
    while True:
        print("\nStudent Grade Tracker")
        print("---------------------")
        print("1. Add student")
        print("2. Add grade")
        print("3. Show all students")
        print("4. Class statistics")
        print("5. Top student")
        print("6. Failing students")
        print("7. Save")
        print("8. Load")
        print("9. Quit")
        
        choice = (input("> ")).strip()
        if choice == "9":
            print("Quiting...")
            break
        elif choice == "1":
            name = input("What is the student name? ").strip()
            if name == "":
                print("Name can't be empty! ")
            else:
                tracker.add_student(name)
                print(f"Student {name} added.")

        elif choice == "2":
            name = input("What is the student name? ").strip()
            s = tracker.find_student(name)
            if s is None:
                print("There's no student! ")
            else:
                subject = input("What is the name of subject? ")
                try:
                    score = float(input("What is the score of this subject? "))
                except ValueError:
                    print("score must be a number! ")
                    continue
                s.add_grade(subject,score)

        elif choice == "3":
            if not tracker.students:
                print("No students yet.")
            else:
                for student in tracker.students:
                    print(f"{student.name}")
                    for grade in student.grades:
                        print(f"  {grade['subject']}: {grade['score']}")
                    print(f"Average: {student.average()}")


        elif choice == "6":
            if not tracker.students:
                print("No students yet.")
            else:
                pass_mark = float(input("Enter pass mark: "))
                failing = tracker.failing_students(pass_mark)
                if not failing:
                    print("No failing students.")
                else:
                    for student in failing:
                        print(f"{student.name}: {student.average()}")


        elif choice == "5":
            if not tracker.students:
                print("No students yet.")
            else:
                top = tracker.top_student()
                print(f"{top.name} with average {round(top.average(), 1)}")


        elif choice == "7":
            tracker.save_to_csv()


        elif choice == "8":
            tracker.load_from_csv()


        elif choice == "4":
            if not tracker.students:
                print("No students yet.")
            else:
                print(f"Class average: {round(tracker.class_average(), 1)}")
                print(f"Top student is {tracker.top_student().name}")
                print(f"number of failing student is {len(tracker.failing_students(50))}")

if __name__ == '__main__':
    main()