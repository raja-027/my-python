
# 1. Sum of 25 and 35
a = 25
b = 35
print("1. Sum =", a + b)


# 2. Swap two variables
a = 25
b = 15
a, b = b, a
print("2. a =", a, "b =", b)


# 3. Area of rectangle
length = 10
breadth = 5
area = length * breadth
print("3. Area =", area)


# 4. Total bill amount
price = 100
quantity = 5
total = price * quantity
print("4. Total Bill =", total)


# 5. Display variables with data types
name = "Raja"
age = 18
height = 5.8
student = True
print("5.", name, type(name))
print(age, type(age))
print(height, type(height))
print(student, type(student))


# 6. Area and perimeter of rectangle
length = 10
breadth = 5
area = length * breadth
perimeter = 2 * (length + breadth)
print("6. Area =", area)
print("Perimeter =", perimeter)


# 7. Simple interest
p = 1000
r = 5
t = 2
si = (p * r * t) / 100
print("7. Simple Interest =", si)


# 8. Comparison operators
a = 10
b = 20
print("8. Equal =", a == b)
print("Not Equal =", a != b)
print("Greater =", a > b)
print("Less =", a < b)
print("Greater or Equal =", a >= b)
print("Less or Equal =", a <= b)


# 9. Check student pass or fail
mark = int(input("9. Enter mark: "))
if mark >= 50:
    print("Pass")
else:
    print("Fail")


# 10. Check number between 10 and 50
num = int(input("10. Enter number: "))
if num >= 10 and num <= 50:
    print("Number is between 10 and 50")
else:
    print("Number is not in range")


# 11. Assignment operators
a = 10
a += 5
print("11. += ", a)
a -= 3
print("-= ", a)
a *= 2
print("*= ", a)
a /= 4
print("/= ", a)


# 12. Sum, difference, product and quotient
a = int(input("12. Enter first number: "))
b = int(input("Enter second number: "))
print("Sum =", a + b)
print("Difference =", a - b)
print("Product =", a * b)
if b != 0:
    print("Quotient =", a / b)
else:
    print("Division not possible")


# 13. Area of rectangle using input
length = int(input("13. Enter length: "))
breadth = int(input("Enter breadth: "))
area = length * breadth
print("Area =", area)


# 14. Total and average of five subjects
a = int(input("14. Enter mark 1: "))
b = int(input("Enter mark 2: "))
c = int(input("Enter mark 3: "))
d = int(input("Enter mark 4: "))
e = int(input("Enter mark 5: "))
total = a + b + c + d + e
average = total / 5
print("Total =", total)
print("Average =", average)


# 15. Product name, price and quantity
name = input("15. Enter product name: ")
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
total = price * quantity
print("Product Name =", name)
print("Final Bill =", total)


# 16. Fewest ₹500, ₹200 and ₹100 notes
amount = int(input("16. Enter amount: "))
n500 = amount // 500
amount = amount % 500
n200 = amount // 200
amount = amount % 200
n100 = amount // 100
print("500 notes =", n500)
print("200 notes =", n200)
print("100 notes =", n100)
