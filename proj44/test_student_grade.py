# Testbench for Student Grade Calculation

from student_grade import calculate_grade


def run_test(marks, expected_grade):

    total, average, grade = calculate_grade(marks)

    print("Marks:", marks)
    print("Total:", total)
    print(f"Average: {average:.2f}%")
    print("Expected Grade:", expected_grade)
    print("Actual Grade  :", grade)

    if grade == expected_grade:
        print("Result: TEST PASSED")
    else:
        print("Result: TEST FAILED")

    print("--------------------------------------")


print("======================================")
print("     STUDENT GRADE TESTBENCH")
print("======================================")

# Test 1
run_test([95, 92, 90, 96, 94], "A+")

# Test 2
run_test([85, 82, 88, 80, 84], "A")

# Test 3
run_test([75, 72, 78, 70, 74], "B")

# Test 4
run_test([55, 58, 52, 50, 56], "D")

# Test 5
run_test([35, 40, 45, 30, 38], "F")

print("TESTBENCH COMPLETED")