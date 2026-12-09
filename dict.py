scores = {
    "Bruce": 95,
    "Tony": 88,
    "Peter": 76
}

total = 0

for name, score in scores.items():
    total += score

    if score >= 90:
        print(name, "Excellent")
    else:
        print(name, "Good")

print("Total:", total)
print("Average:", total / len(scores))