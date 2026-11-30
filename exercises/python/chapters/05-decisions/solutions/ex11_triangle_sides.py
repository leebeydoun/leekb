"""Exercise 11: Triangle sides (solution)"""

a = input("Side a: ")
b = input("Side b: ")
c = input("Side c: ")
if not (a.isdigit() and b.isdigit() and c.isdigit()):
    print("Each side must be a whole number above 0.")
else:
    a = int(a)
    b = int(b)
    c = int(c)
    if a == 0 or b == 0 or c == 0:
        print("Each side must be a whole number above 0.")
    elif a + b <= c or a + c <= b or b + c <= a:
        print("These sides don't make a triangle.")
    elif a == b == c:
        print("An equilateral triangle.")
    elif a == b or b == c or a == c:
        # all three can't be equal here, because the branch above would have run
        print("An isosceles triangle.")
    else:
        print("A scalene triangle.")
