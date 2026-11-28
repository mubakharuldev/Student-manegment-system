
# ==================================================
#       STUDENT MANAGEMENT SYSTEM
#       Created with Python Basic to Loops
# ==================================================

print("=" * 55)
print("          WELCOME TO STUDENT MANAGEMENT SYSTEM")
print("=" * 55)

# Student Database
students = []

# Main Variables
school_name = "Python Learning Academy"
admin_name = "Admin"

print("\nSchool:", school_name)
print("Logged in as:", admin_name)

# Main Menu Loop
while True:

    print("\n")
    print("=" * 55)
    print("                  MAIN MENU")
    print("=" * 55)

    print("1. Add New Student")
    print("2. Show All Students")
    print("3. Search Student")
    print("4. Calculate Student Result")
    print("5. Show Total Students")
    print("6. Delete Student")
    print("7. Show Class Statistics")
    print("8. Exit Program")

    print("=" * 55)

    choice = input("Enter your choice (1-8): ")

    # ----------------------------------------------
    # OPTION 1: ADD NEW STUDENT
    # ----------------------------------------------

    if choice == "1":

        print("\n--- ADD NEW STUDENT ---")

        student_id = input("Enter Student ID: ")

        # Check duplicate ID
        duplicate = False

        for student in students:
            if student["id"] == student_id:
                duplicate = True
                break

        if duplicate:
            print("Error: Student ID already exists!")
            continue

        name = input("Enter Student Name: ")
        age = input("Enter Student Age: ")

        # Validate age
        while not age.isdigit() or int(age) <= 0:
            print("Please enter a valid age!")
            age = input("Enter Student Age: ")

        age = int(age)

        department = input("Enter Department: ")

        # Collect marks
        print("\nEnter Subject Marks (0-100)")

        subjects = ["Bangla", "English", "Math", "Science", "ICT"]

        marks = {}

        for subject in subjects:

            mark = input(subject + " Marks: ")

            while not mark.isdigit() or int(mark) > 100:
                print("Invalid marks! Enter 0 to 100.")
                mark = input(subject + " Marks: ")

            marks[subject] = int(mark)

        # Save student
        student_data = {
            "id": student_id,
            "name": name,
            "age": age,
            "department": department,
            "marks": marks
        }

        students.append(student_data)

        print("\nStudent Added Successfully!")
        print("Student Name:", name)
        print("Student ID:", student_id)

    # ----------------------------------------------
    # OPTION 2: SHOW ALL STUDENTS
    # ----------------------------------------------

    elif choice == "2":

        print("\n--- ALL STUDENTS ---")

        if len(students) == 0:
            print("No students found!")

        else:

            for student in students:

                print("\n-----------------------------")
                print("Student ID:", student["id"])
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Department:", student["department"])

                print("Marks:")

                for subject, mark in student["marks"].items():
                    print(subject, ":", mark)

                print("-----------------------------")

    # ----------------------------------------------
    # OPTION 3: SEARCH STUDENT
    # ----------------------------------------------

    elif choice == "3":

        print("\n--- SEARCH STUDENT ---")

        search_id = input("Enter Student ID: ")

        found = False

        for student in students:

            if student["id"] == search_id:

                found = True

                print("\nStudent Found!")
                print("ID:", student["id"])
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Department:", student["department"])

                break

        if not found:
            print("Student Not Found!")

    # ----------------------------------------------
    # OPTION 4: CALCULATE RESULT
    # ----------------------------------------------

    elif choice == "4":

        print("\n--- STUDENT RESULT ---")

        search_id = input("Enter Student ID: ")

        found = False

        for student in students:

            if student["id"] == search_id:

                found = True

                total_marks = 0

                for subject, mark in student["marks"].items():

                    total_marks += mark

                total_subjects = len(student["marks"])

                average = total_marks / total_subjects

                # Grade Calculation
                if average >= 80:
                    grade = "A+"

                elif average >= 70:
                    grade = "A"

                elif average >= 60:
                    grade = "A-"

                elif average >= 50:
                    grade = "B"

                elif average >= 40:
                    grade = "C"

                elif average >= 33:
                    grade = "D"

                else:
                    grade = "F"

                print("\n==============================")
                print("       STUDENT REPORT")
                print("==============================")

                print("Name:", student["name"])
                print("ID:", student["id"])

                print("\nSubject Results:")

                for subject, mark in student["marks"].items():

                    print(subject, ":", mark)

                print("\nTotal Marks:", total_marks)
                print("Average:", round(average, 2))
                print("Grade:", grade)

                if grade == "F":
                    print("Status: Failed")

                else:
                    print("Status: Passed")

                print("==============================")

                break

        if not found:
            print("Student Not Found!")

    # ----------------------------------------------
    # OPTION 5: TOTAL STUDENTS
    # ----------------------------------------------

    elif choice == "5":

        total_students = len(students)

        print("\nTotal Registered Students:", total_students)

        if total_students == 0:
            print("No students registered yet.")

        elif total_students == 1:
            print("There is only one student.")

        else:
            print("There are multiple students.")

    # ----------------------------------------------
    # OPTION 6: DELETE STUDENT
    # ----------------------------------------------

    elif choice == "6":

        print("\n--- DELETE STUDENT ---")

        delete_id = input("Enter Student ID to delete: ")

        found = False

        for student in students:

            if student["id"] == delete_id:

                found = True

                print("Student:", student["name"])

                confirm = input("Are you sure? (yes/no): ")

                if confirm.lower() == "yes":

                    students.remove(student)

                    print("Student Deleted Successfully!")

                else:

                    print("Deletion Cancelled!")

                break

        if not found:
            print("Student Not Found!")

    # ----------------------------------------------
    # OPTION 7: CLASS STATISTICS
    # ----------------------------------------------

    elif choice == "7":

        print("\n--- CLASS STATISTICS ---")

        if len(students) == 0:

            print("No data available!")

        else:

            total_students = len(students)

            total_class_marks = 0
            passed_students = 0
            failed_students = 0

            for student in students:

                student_total = 0

                for mark in student["marks"].values():

                    student_total += mark

                student_average = student_total / len(student["marks"])

                total_class_marks += student_average

                if student_average >= 33:
                    passed_students += 1

                else:
                    failed_students += 1

            class_average = total_class_marks / total_students

            print("\nTotal Students:", total_students)
            print("Passed Students:", passed_students)
            print("Failed Students:", failed_students)
            print("Class Average:", round(class_average, 2))

    # ----------------------------------------------
    # OPTION 8: EXIT PROGRAM
    # ----------------------------------------------

    elif choice == "8":

        print("\nThank you for using our system!")
        print("Keep Learning Python!")
        print("Goodbye!")

        break

    # ----------------------------------------------
    # INVALID OPTION
    # ----------------------------------------------

    else:

        print("\nInvalid Choice!")
        print("Please select a number between 1 and 8.")

        continue

    # Continue Message
    print("\nReturning to Main Menu...")

# ==================================================
#                 PROGRAM ENDED
# ==================================================
