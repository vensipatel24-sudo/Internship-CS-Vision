
# Student Profile and Academic Information Program

print("======================================")
print(" STUDENT PROFILE AND ACADEMIC DETAILS ")
print("======================================")

# Accept student basic details
student_name = input("Enter Student Name: ")
student_id = input("Enter Student ID: ")
age = int(input("Enter Student Age: "))
gender = input("Enter Gender: ")

# Accept course details
course = input("Enter Course Name: ")
semester = input("Enter Semester: ")

# Validate number of subjects
while True:
    try:
        num_subjects = int(input("Enter Number of Subjects: "))
        if num_subjects > 0:
            break
        else:
            print("Number of subjects must be greater than zero.")
    except ValueError:
        print("Please enter a valid number.")

# Accept subject-wise marks
subjects = []
total_marks = 0
maximum_marks = 0

for i in range(num_subjects):
    print("\nSubject", i + 1)

    subject_name = input("Enter Subject Name: ")

    while True:
        try:
            max_marks = float(input("Enter Maximum Marks: "))
            obtained_marks = float(input("Enter Obtained Marks: "))

            if max_marks <= 0:
                print("Maximum marks must be greater than zero.")
            elif obtained_marks < 0 or obtained_marks > max_marks:
                print("Obtained marks must be between 0 and maximum marks.")
            else:
                break
        except ValueError:
            print("Please enter valid numeric marks.")

    subjects.append((subject_name, obtained_marks, max_marks))

    total_marks += obtained_marks
    maximum_marks += max_marks

# Calculate academic results
average_marks = total_marks / num_subjects
percentage = (total_marks / maximum_marks) * 100

# Display student academic summary
print("\n======================================")
print("       STUDENT ACADEMIC SUMMARY       ")
print("======================================")

print("Student Name :", student_name)
print("Student ID   :", student_id)
print("Age          :", age)
print("Gender       :", gender)
print("Course       :", course)
print("Semester     :", semester)

print("\n----------- SUBJECT DETAILS -----------")

for subject, marks, maximum in subjects:
    print(subject, ":", marks, "/", maximum)

print("\n----------- RESULT DETAILS ------------")
print("Total Marks   :", total_marks, "/", maximum_marks)
print("Average Marks :", round(average_marks, 2))
print("Percentage    :", round(percentage, 2), "%")

print("======================================")
print("       END OF STUDENT REPORT           ")
print("======================================")
