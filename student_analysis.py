import numpy as np

# Student Marks Dataset

marks = np.array([
    [85, 78, 90],
    [65, 70, 60],
    [92, 95, 88],
    [45, 50, 40],
    [75, 80, 85]
])

print("===== STUDENT PERFORMANCE ANALYSIS =====")

print("\nStudent Marks:")
print(marks)

# Total marks of each student

total = np.sum(marks, axis=1)

print("\nTotal Marks:")
print(total)

# Average marks of each student

average = np.mean(marks, axis=1)

print("\nAverage Marks:")
print(average)

#find the topper 

topper_index=np.argmax(total)
highest_total=np.max(total)
print("\n Topper Details:")
print("Student Number:", topper_index + 1)
print("Total Marks:", highest_total)


result = np.all(marks >= 40, axis=1)
print("\nPass/Fail Status:")
print(result)
print(np.where(result, "Pass", "Fail"))

# Subject-wise average

subject_average = np.mean(marks, axis=0)

print("\nSubject-wise Average:")
print("Python:", subject_average[0])
print("Mathematics:", subject_average[1])
print("Statistics:", subject_average[2])

subjects = np.array(["Python", "Mathematics", "Statistics"])

highest_index = np.argmax(subject_average)
lowest_index = np.argmin(subject_average)

print("\nSubject Analysis:")
print("Highest Scoring Subject:", subjects[highest_index])
print("Lowest Scoring Subject:", subjects[lowest_index])

print("\n========== FINAL PROJECT REPORT ==========")

print("Total Students:", len(marks))
print("Class Average:", np.mean(marks))
print("Class Highest Marks:", np.max(marks))
print("Class Lowest Marks:", np.min(marks))

print("Total Passed:", np.sum(result))
print("Total Failed:", np.sum(~result))

print("Topper: Student", topper_index + 1)
print("Highest Scoring Subject:", subjects[highest_index])
print("Lowest Scoring Subject:", subjects[lowest_index])

print("\n========== REPORT COMPLETED ==========")