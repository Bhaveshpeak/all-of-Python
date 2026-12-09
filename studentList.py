students = {
    "Bruce" : 67,
    "Tony" : 57,
    "Barry" : 77,
    "Soni" : 54,
    "Nobita" : 39
}
total = 0

passed = set()

for name, marks in students.items():
    if marks >= 40:
        passed.add(name)

for name, marks in students.items():
    total += marks
avg = total/(len(students))
print(len(students))
print(passed)
print(avg)
print(total)
