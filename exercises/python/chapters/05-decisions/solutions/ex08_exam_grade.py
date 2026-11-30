"""Exercise 8: Exam grade (solution)"""

answer = input("Mark: ")
if not answer.isdigit():
    print("Type the mark as a whole number.")
else:
    mark = int(answer)
    if mark > 100:
        print("A mark can't be more than 100.")
    elif mark >= 70:
        print("Grade: A")
    elif mark >= 60:
        print("Grade: B")
    elif mark >= 50:
        print("Grade: C")
    elif mark >= 40:
        print("Grade: D")
    else:
        print("Grade: U")
