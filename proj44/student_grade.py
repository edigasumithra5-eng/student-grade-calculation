# Student Grade Calculation System
# Python GitHub Project

def calculate_grade(marks):
    total = sum(marks)
    average = total / len(marks)

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    return total, average, grade


print("==========================================")
print("       STUDENT GRADE CALCULATION")
print("==========================================")

try:
    name = input("Enter Student Name: ")

    marks = []

    for i in range(5):
        mark = float(input(f"Enter marks for Subject {i + 1}: "))

        if mark < 0 or mark > 100:
            print("Marks must be between 0 and 100.")
            exit()

        marks.append(mark)

    total, average, grade = calculate_grade(marks)

    print("\n------------- RESULT ----------------")
    print("Student Name :", name)
    print("Total Marks  :", total, "/ 500")
    print(f"Average      : {average:.2f}%")
    print("Grade        :", grade)

    if grade == "F":
        print("Status       : FAIL")
    else:
        print("Status       : PASS")

    print("-------------------------------------")

except ValueError:
    print("Invalid input! Please enter numeric marks.")