marks = {
    "Maths": 85,
    "Physics": 90,
    "English": 80
}

print("Subject Marks:", marks)

total = sum(marks.values())
print("Total Marks:", total)

average = total / len(marks)
print("Average Marks:", average)

if average >= 90:
    print("Grade: A")
elif average >= 80:
    print("Grade: B")
elif average >= 60:
    print("Grade: C")
else:
    print("Grade: D")