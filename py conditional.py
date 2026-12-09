
# 1. Check positive, negative or zero
num = int(input("1. Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# 2. Check even or odd
num = int(input("2. Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# 3. Check voting eligibility
age = int(input("3. Enter age: "))

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")


# 4. Find larger of two numbers
a = int(input("4. Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Larger =", a)
elif b > a:
    print("Larger =", b)
else:
    print("Both are equal")


# 5. Check divisibility by 3 and 5
num = int(input("5. Enter a number: "))

if num % 3 == 0 and num % 5 == 0:
    print("Divisible by both 3 and 5")
else:
    print("Not divisible by both 3 and 5")


# 6. Calculate grade
mark = int(input("6. Enter marks (0-100): "))

if mark >= 90:
    print("Grade A")
elif mark >= 75:
    print("Grade B")
elif mark >= 60:
    print("Grade C")
elif mark >= 40:
    print("Grade D")
elif mark >= 0:
    print("Grade F")
else:
    print("Invalid marks")


# 7. Find largest of three numbers
a = int(input("7. Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest =", a)
elif b >= a and b >= c:
    print("Largest =", b)
else:
    print("Largest =", c)


# 8. Check leap year
year = int(input("8. Enter year: "))

if year % 400 == 0:
    print("Leap Year")
elif year % 4 == 0 and year % 100 != 0:
    print("Leap Year")
else:
    print("Not a Leap Year")


# 9. Display day of the week
day = int(input("9. Enter number (1-7): "))

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")
else:
    print("Invalid day")


# 10. Simple calculator
a = float(input("10. Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    print("Result =", a + b)
elif op == "-":
    print("Result =", a - b)
elif op == "*":
    print("Result =", a * b)
elif op == "/":
    if b != 0:
        print("Result =", a / b)
    else:
        print("Division by zero not possible")
else:
    print("Invalid operator")
