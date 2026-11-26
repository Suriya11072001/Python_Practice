#Exercise 5: Conditional Logic with Operators 
# Grade calculator
#example:1
score = 85 
if score >= 90: 
    grade = "A" 
elif score >= 80: 
    grade = "B" 
elif score >= 70: 
    grade = "C" 
elif score >= 60: 
    grade = "D" 
else: grade = "F" 
print(f"Score: {score}") 
print(f"Grade: {grade}") 
# Check if passing 
is_passing = score >= 60 
print(f"Passing: {is_passing}") 
#example2:
age=21
experience=2
if age>=21 and experience>=1:
    print("Eligible for Job")
else:
    print("Not Eligible for Job")