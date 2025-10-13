# Grade Calculator for 5 Students

# Lists for names and scores
names = ["Alice", "Brian", "Cynthia", "Derrick", "Emily"]
scores = [79, 68, 56, 44, 35]

print("Grade Report\n-------------")

# Loop through each student and assign grades
for i in range(5):
    score = scores[i]
    
    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    else:
        grade = "Fail"
    
    print(f"Name: {names[i]}, Score: {score}, Grade: {grade}")
