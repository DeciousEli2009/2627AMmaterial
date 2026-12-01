score = int(input("Put the percentage on the assignment: "))

# Letter grade setup
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"
if grade == "A" or grade == "F":
    print(f"Your grade is an {grade}")

else:
    print(f"Your grade was a {grade}")
