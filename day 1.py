
# LEVEL 1: CREATE AND ACCESS

# Q1. Marks record
marks = [78, 85, 62, 90, 71]
print("Q1. List =", marks)
print("First mark =", marks[0])
print("Last mark =", marks[-1])
print("Number of marks =", len(marks))


# Q2. Numbered fruit list
fruits = ["apple", "banana", "mango", "grapes"]
print("\nQ2.")
for i in range(len(fruits)):
    print(i + 1, fruits[i])


# Q3. Read marks from user
n = int(input("\nQ3. How many marks? "))
marks = []
for i in range(n):
    mark = int(input("Enter mark: "))
    marks.append(mark)
print("Marks =", marks)


# Q4. Correct a record
marks = [78, 85, 62, 90, 71]
marks[2] = 95
marks.append(88)
print("\nQ4. Updated marks =", marks)


# LEVEL 2: TRAVERSE AND CALCULATE

# Q5. Weekly sales total without sum()
sales = [1200, 850, 920, 1500, 700]
total = 0
for x in sales:
    total += x
print("\nQ5. Total sales =", total)


# Q6. Average sales
sales = [1200, 850, 920, 1500, 700]
total = 0
for x in sales:
    total += x
average = total / len(sales)
print("\nQ6. Average sales =", average)


# Q7. Hottest day without max()
temp = [31, 29, 34, 36, 30]
highest = temp[0]
for x in temp:
    if x > highest:
        highest = x
print("\nQ7. Highest temperature =", highest)


# Q8. Coldest day
temp = [31, 29, 34, 36, 30]
lowest = temp[0]
for x in temp:
    if x < lowest:
        lowest = x
print("\nQ8. Lowest temperature =", lowest)


# Q9. Even and odd count
numbers = [12, 7, 9, 20, 5, 8]
even = 0
odd = 0
for x in numbers:
    if x % 2 == 0:
        even += 1
    else:
        odd += 1
print("\nQ9. Even count =", even)
print("Odd count =", odd)


# Q10. Students who passed
marks = [78, 45, 90, 33, 67, 82]
count = 0
for x in marks:
    if x >= 60:
        count += 1
print("\nQ10. Passed students =", count)


# LEVEL 3: SEARCH AND CHANGE

# Q11. Find a roll number
roll = [101, 105, 102, 108, 103]
search = int(input("\nQ11. Enter roll number: "))
found = False
for i in range(len(roll)):
    if roll[i] == search:
        print("Position =", i)
        found = True
        break
if not found:
    print("Not found")


# Q12. Count candidate A votes
votes = ["A", "B", "A", "C", "A", "B"]
count = 0
for x in votes:
    if x == "A":
        count += 1
print("\nQ12. Votes for A =", count)


# Q13. All positions of value 4
numbers = [4, 2, 4, 7, 4]
print("\nQ13.")
for i in range(len(numbers)):
    if numbers[i] == 4:
        print("Position =", i)


# Q14. Waiting queue
queue = ["Ravi", "Meena", "Karan"]
queue.append("Asha")
queue.insert(0, "Divya")

served = queue.pop(0)
queue.remove("Meena")

print("\nQ14. Served =", served)
print("Waiting queue =", queue)


# Q15. Fix sensor readings
readings = [12, -5, 8, -1, 20]
for i in range(len(readings)):
    if readings[i] < 0:
        readings[i] = 0
print("\nQ15. Corrected readings =", readings)


# Q16. Square areas
sides = [1, 2, 3, 4, 5]
areas = []
for x in sides:
    areas.append(x * x)
print("\nQ16. Square areas =", areas)


# LEVEL 4: BUILD NEW LISTS

# Q17. Split even and odd
numbers = [10, 15, 22, 7, 8, 9]
even = []
odd = []
for x in numbers:
    if x % 2 == 0:
        even.append(x)
    else:
        odd.append(x)
print("\nQ17. Even =", even)
print("Odd =", odd)


# Q18. Reverse a list without reverse() or slicing
numbers = [1, 2, 3, 4, 5]
rev = []
for i in range(len(numbers) - 1, -1, -1):
    rev.append(numbers[i])
print("\nQ18. Reversed list =", rev)


# Q19. Students in both clubs
python_club = ["Asha", "Ravi", "Meena", "Karan"]
ai_club = ["Meena", "Divya", "Ravi"]
common = []
for x in python_club:
    if x in ai_club:
        common.append(x)
print("\nQ19. Common students =", common)


# Q20. Remove duplicate registrations
roll = [101, 105, 102, 105, 103, 101]
unique = []
for x in roll:
    if x not in unique:
        unique.append(x)
print("\nQ20. Unique roll numbers =", unique)


# Q21. Number that appears once
numbers = [4, 1, 2, 1, 2]
for x in numbers:
    if numbers.count(x) == 1:
        print("\nQ21. Number appearing once =", x)
        break


# Q22. Second highest score without sorting
scores = [45, 88, 67, 90, 82]
highest = scores[0]
second = scores[0]

for x in scores:
    if x > highest:
        second = highest
        highest = x
    elif x > second and x != highest:
        second = x

print("\nQ22. Second highest score =", second)
