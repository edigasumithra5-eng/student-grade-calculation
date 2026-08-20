# Student Grade Calculation System Using Python

## 📌 Project Title

**Student Grade Calculation System Using Python**

## 📖 Description

The Student Grade Calculation System is a Python-based project that calculates a student's total marks, average percentage, grade, and pass/fail status.

The program accepts marks for five subjects and calculates the final result based on the average marks. It is designed as a simple educational project that can be developed and executed using Visual Studio Code and uploaded to GitHub.

## 🎯 Objectives

* Accept marks for multiple subjects.
* Calculate total marks.
* Calculate average percentage.
* Assign a grade automatically.
* Display pass/fail status.
* Test the grade calculation using different test cases.
* Practice Python programming concepts.

## 🛠️ Technologies Used

* Python 3
* Visual Studio Code
* Git
* GitHub

## 📂 Project Structure

```text id="0c0pkk"
student-grade-calculator/
│
├── student_grade.py
├── test_student_grade.py
├── README.md
└── output.txt
```

## ⚙️ Working Principle

```text id="2w7xmx"
              START
                |
                v
        Enter Student Name
                |
                v
       Enter Subject Marks
                |
                v
         Calculate Total
                |
                v
        Calculate Average
                |
                v
         Assign Grade
                |
                v
       Display Final Result
                |
                v
               END
```

## 🧮 Calculation

Total marks:

```text id="k5s8jg"
Total = Subject1 + Subject2 + Subject3 + Subject4 + Subject5
```

Average:

```text id="f6gy72"
Average = Total / 5
```

## 📊 Grade Criteria

|  Average | Grade | Status |
| -------: | :---: | :----- |
|   90–100 |   A+  | PASS   |
|    80–89 |   A   | PASS   |
|    70–79 |   B   | PASS   |
|    60–69 |   C   | PASS   |
|    50–59 |   D   | PASS   |
| Below 50 |   F   | FAIL   |

## ▶️ How to Run in VS Code

### Step 1: Install Python

Install Python 3 on your computer.

### Step 2: Open the Project

Open the `student-grade-calculator` folder in Visual Studio Code.

### Step 3: Open Terminal

Select:

```text id="7k2d1p"
Terminal → New Terminal
```

### Step 4: Run the Program

```bash id="h17h21"
python student_grade.py
```

## 🧪 Run the Testbench

Run:

```bash id="yubn6r"
python test_student_grade.py
```

## 📤 Sample Program Output

```text id="rq5m58"
==========================================
       STUDENT GRADE CALCULATION
==========================================

Enter Student Name: Rahul
Enter marks for Subject 1: 85
Enter marks for Subject 2: 78
Enter marks for Subject 3: 92
Enter marks for Subject 4: 88
Enter marks for Subject 5: 80

------------- RESULT ----------------
Student Name : Rahul
Total Marks  : 423.0 / 500
Average      : 84.60%
Grade        : A
Status       : PASS
-------------------------------------
```

## 🧪 Testbench Output

```text id="zuj7vl"
======================================
     STUDENT GRADE TESTBENCH
======================================

Marks: [95, 92, 90, 96, 94]
Total: 467
Average: 93.40%
Expected Grade: A+
Actual Grade  : A+
Result: TEST PASSED

Marks: [85, 82, 88, 80, 84]
Total: 419
Average: 83.80%
Expected Grade: A
Actual Grade  : A
Result: TEST PASSED

Marks: [75, 72, 78, 70, 74]
Total: 369
Average: 73.80%
Expected Grade: B
Actual Grade  : B
Result: TEST PASSED

Marks: [55, 58, 52, 50, 56]
Total: 271
Average: 54.20%
Expected Grade: D
Actual Grade  : D
Result: TEST PASSED

Marks: [35, 40, 45, 30, 38]
Total: 188
Average: 37.60%
Expected Grade: F
Actual Grade  : F
Result: TEST PASSED

TESTBENCH COMPLETED
```

## 🧪 Test Cases

| Test | Marks              | Expected Grade | Result |
| ---- | ------------------ | :------------: | :----: |
| 1    | 95, 92, 90, 96, 94 |       A+       |  PASS  |
| 2    | 85, 82, 88, 80, 84 |        A       |  PASS  |
| 3    | 75, 72, 78, 70, 74 |        B       |  PASS  |
| 4    | 55, 58, 52, 50, 56 |        D       |  PASS  |
| 5    | 35, 40, 45, 30, 38 |        F       |  PASS  |

## ✨ Features

* Simple Python program.
* Five-subject mark calculation.
* Automatic grade assignment.
* Pass/fail detection.
* Input validation.
* Separate testbench.
* Easy to run in VS Code.
* Suitable for GitHub.

## 🚀 Future Enhancements

* Add more subjects.
* Add student roll number.
* Calculate CGPA.
* Store student records.
* Add a graphical user interface.
* Export results to CSV or PDF.
* Add a database.
* Create a web-based student management system.

## 🎓 Applications

* Student academic projects.
* College practical projects.
* School grade calculation.
* Python programming practice.
* GitHub mini-project.

## 📜 Conclusion

The Student Grade Calculation System demonstrates Python functions, loops, conditional statements, user input, arithmetic calculations, validation, and testing.

The project is simple, easy to understand, and suitable for beginners who want to create and upload a Python project to GitHub.
