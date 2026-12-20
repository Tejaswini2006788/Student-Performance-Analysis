import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read CSV dataset
df = pd.read_csv("student marks.csv")

# Calculate average marks
subjects = ['Python', 'Pandas', 'NumPy']
df['Average'] = np.mean(df[subjects], axis=1)

# Display student data
print("STUDENT PERFORMANCE ANALYSIS")
print(df)

# Highest and lowest average
print("Highest Average:", df['Average'].max())
print("Lowest Average:", df['Average'].min())
# Top 3 Performing Students

top_students = df.nlargest(3, 'Average')

print("\nTOP 3 PERFORMING STUDENTS")
print(top_students[['Name', 'Average']])
# Pass Percentage Calculation

pass_marks = 40

df['Result'] = df[subjects].ge(pass_marks).all(axis=1)

total_students = len(df)
passed_students = df['Result'].sum()

pass_percentage = (passed_students / total_students) * 100

print("\nPASS PERCENTAGE")
print("Total Students:", total_students)
print("Passed Students:", passed_students)
print("Failed Students:", total_students - passed_students)
print("Pass Percentage:", pass_percentage, "%")

# Subject-wise average
print("Subject Average:")
print(df[subjects].mean())
# Highest and Lowest Performing Subject

subject_avg = df[subjects].mean()

print("\nBEST PERFORMING SUBJECT:")
print(subject_avg.idxmax())

print("\nLOWEST PERFORMING SUBJECT:")
print(subject_avg.idxmin())
# Create bar chart
plt.bar(df['Name'], df['Average'])
plt.title("Student Performance Analysis")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.show()
# Create Pie Chart
subject_avg = df[subjects].mean()
plt.figure(figsize=(7, 7))
plt.pie(
    subject_avg,
    labels=subjects,
    autopct='%1.1f%%',
    startangle=90
)
plt.title("Subject-wise Performance Distribution")

plt.show()
# Student Performance Ranking
df['Rank'] = df['Average'].rank(
    ascending=False,
    method='min'
)
df = df.sort_values('Rank')
print("\nSTUDENT PERFORMANCE RANKING")
print(df[['Name', 'Average', 'Rank']])
# Student Grade Analysis
def calculate_grade(average):
    if average >= 90:
        return "A Grade"
    elif average >= 75:
        return "B Grade"
    elif average >= 60:
        return "C Grade"
    elif average >= 40:
        return "D Grade"
    else:
        return "Fail"
df['Grade'] = df['Average'].apply(calculate_grade)
print("\nSTUDENT GRADE ANALYSIS")
print(df[['Name', 'Average', 'Grade']])
# Student Grade Analysis
def calculate_grade(average):
    if average >= 90:
        return "A Grade"
    elif average >= 75:
        return "B Grade"
    elif average >= 60:
        return "C Grade"
    elif average >= 40:
        return "D Grade"
    else:
        return "Fail"
df['Grade'] = df['Average'].apply(calculate_grade)
print("\nSTUDENT GRADE ANALYSIS")
print(df[['Name', 'Average', 'Grade']])
# Grade Distribution Chart
grade_count = df['Grade'].value_counts()
plt.figure(figsize=(7, 7))
plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct='%1.1f%%',
    startangle=90
)
plt.title("Student Grade Distribution")
plt.show()
# Student Performance Summary
print("\n===== STUDENT PERFORMANCE SUMMARY =====")

print("Total Students:", len(df))
print("Class Average:", round(df['Average'].mean(), 2))
print("Highest Average:", round(df['Average'].max(), 2))
print("Lowest Average:", round(df['Average'].min(), 2))

print("\nTop Performing Student:")
top_student = df.loc[df['Average'].idxmax()]
print(top_student['Name'], "-", round(top_student['Average'], 2))

print("\nNeeds Improvement:")
low_student = df.loc[df['Average'].idxmin()]
print(low_student['Name'], "-", round(low_student['Average'], 2))
