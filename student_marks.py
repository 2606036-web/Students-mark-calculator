# Student Marks Calculator

# Accept marks for three subjects
maths = float(input("Enter Mathematics marks: "))
python = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

# Calculate total and average
total = maths + python + chemistry
average = total / 3

# Assign grade based on average
if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

# Display the result
print("\n----- STUDENT RESULT -----")
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
