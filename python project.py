import csv
import os
from datetime import date

class Student_Attendance_System:

    def __init__(self):
        self.file = "attendance.csv"

        if not os.path.exists(self.file):
            with open(self.file, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Date", "Student ID", "Student Name", "Status"])
#....................MARK_ATTENDANCE..........................
    def mark_attendance(self):

        student_id = input("Enter Student ID: ")
        student_name = input("Enter Student Name: ")

        print("\n1. Present")
        print("2. Absent")
        print("3. Leave")

        choice = input("Choose Status: ")

        if choice == "1":
            status = "Present"
        elif choice == "2":
            status = "Absent"
        elif choice == "3":
            status = "Leave"
        else:
            print("Invalid Choice")
            return

        today = date.today()

        with open(self.file, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([today, student_id, student_name, status])

        print("Attendance Saved Successfully")
# ........................VIEW_RECORD.......................
    def view_records(self):

        try:
            with open(self.file, "r") as f:
                reader = csv.reader(f)

                print("\n===== ATTENDANCE RECORDS =====\n")

                for row in reader:
                    print(row)

        except FileNotFoundError:
            print("No Records Found")
# ...................SEARCH_STUDENT.................
    def search_student(self):

        search_id = input("Enter Student ID: ")

        found = False

        with open(self.file, "r") as f:
            reader = csv.reader(f)

            for row in reader:
                if len(row) > 1 and row[1] == search_id:
                    print(row)
                    found = True

        if not found:
            print("Student Record Not Found")

    def attendance_pert(self):

        search_id = input("Enter Student ID: ")

        total = 0
        present = 0

        with open(self.file, "r") as f:
            reader = csv.reader(f)

            next(reader)

            for row in reader:

                if row[1] == search_id:
                    total += 1

                    if row[3] == "Present":
                        present += 1

        if total == 0:
            print("No Attendance Found")
        else:
            pert = (present / total) * 100
            print(f"Attendance Pert = {pert:.2f}%")

    def menu(self):

        while True:

            print("\n===== ATTENDANCE MANAGEMENT SYSTEM =====")

            print("1. Mark Attendance")
            print("2. View Records")
            print("3. Search Student")
            print("4. Attendance Pert")
            print("5. Exit")

            choice = input("Enter Choice: ")

            if choice == "1":
                self.mark_attendance()

            elif choice == "2":
                self.view_records()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.attendance_pert()

            elif choice == "5":
                print("Program Closed")
                break

            else:
                print("Invalid Choice")


if __name__ == "__main__":
    system = Student_Attendance_System()
    system.menu()
