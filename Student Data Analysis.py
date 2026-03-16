import numpy as np

# Task 2: Student Data Analysis
print("=== TASK 2: STUDENT ANALYSIS ===")
Student_data = {
    "st-1":{"Maths":85,"Urdu":70,"Sindhi":40,"Chemistry":90,"Physics":60},
    "st-2":{"Maths":70,"Urdu":75,"Sindhi":40,"Chemistry":90,"Physics":60},
    "st-3":{"Maths":80,"Urdu":70,"Sindhi":95,"Chemistry":90,"Physics":60},
    "st-4":{"Maths":80,"Urdu":70,"Sindhi":50,"Chemistry":85,"Physics":60},
    "st-5":{"Maths":80,"Urdu":75,"Sindhi":40,"Chemistry":90,"Physics":60}
}

subjects = ["Maths", "Urdu", "Sindhi", "Chemistry", "Physics"]

# 1. Max and Min marks in every subject with StudentID
print("1. SUBJECT-WISE MAX/MIN:")
for subject in subjects:
    marks = [Student_data[st][subject] for st in Student_data]
    max_st = max(Student_data, key=lambda x: Student_data[x][subject])
    min_st = min(Student_data, key=lambda x: Student_data[x][subject])
    print(f"   {subject}: Max={max(Student_data[max_st][subject])} ({max_st}), Min={min(Student_data[min_st][subject])} ({min_st})")

# 2. Max and Min marks of every student with subject name
print("\n2. STUDENT-WISE MAX/MIN:")
for student in Student_data:
    marks = list(Student_data[student].values())
    max_subject = max(Student_data[student], key=Student_data[student].get)
    min_subject = min(Student_data[student], key=Student_data[student].get)
    print(f"   {student}: Max={max(marks)} ({max_subject}), Min={min(marks)} ({min_subject})")

# 3. Rank students on total marks
print("\n3. STUDENT RANKING (Total Marks):")
student_totals = {}
for student in Student_data:
    total = sum(Student_data[student].values())
    student_totals[student] = total

sorted_students = sorted(student_totals.items(), key=lambda x: x[1], reverse=True)
for rank, (student, total) in enumerate(sorted_students, 1):
    print(f"   Rank {rank}: {student} - {total}/500 marks")