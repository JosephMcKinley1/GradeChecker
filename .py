# Grade Checker Script
# Input Grade Below
score = 

# Boolean value
passed = score >= 60

# Flow control with comparison operator
if score >= 90:
    grade = "A"
    print(f"Score: {score} - Grade: {grade}")
elif score >= 80:
    grade = "B"
    print(f"Score: {score} - Grade: {grade}")
elif score >= 70:
    grade = "C"
    print(f"Score: {score} - Grade: {grade}")
else:
    grade = "F"
    print(f"Score: {score} - Grade: {grade}")

# Boolean operator
if passed and score >= 80:
    print("Great job! You passed with a strong grade!")
else:
    print("Keep working hard!")
