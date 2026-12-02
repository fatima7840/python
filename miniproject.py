import numpy as np

students = np.array([
    [85, 90, 80],
    [70, 75, 65],
    [95, 92, 98],
    [35, 40, 30],
    [80, 85, 88]
])

student_names = np.array([
    "Raj",
    "Amit",
    "Priya",
    "Rohan",
    "Neha"
])
subjects=["python", "math", "science"]

# calculate total marks for each student
total_marks = np.sum(students, axis=1)

# calculate average marks for each student
average_marks = np.mean(students, axis=1)

# calculate subject averages
subject_averages = np.mean(students, axis=0)

# find the highest and lowest marks for each student
highest=np.max(students)
lowest=np.min(students)

# highest performing students
top=np.argmax(average_marks)

# passed and failed students
passed=average_marks>=40
failed=average_marks<40

# sort students based on average marks
sorted=np.sort(average_marks)[::-1]

# standard deviation of each subject
std_dev = np.std(students, axis=0)

subject_averages = np.mean(students, axis=0)
above50=subject_averages>50

# second highest average
second_highest=sorted[1]

print("STUDENT PERFORMANCE REPORT")
print("-"*35)

for i in range(len(student_names)):
    print("name:", student_names[i])
    print("total marks:", total_marks[i])
    print("average marks:",round(average_marks[i], 2)) 
    
    if average_marks[i] >= 90:
        grade = "A+"
    elif average_marks[i] >= 80:
        grade = "A"
    elif average_marks[i] >= 70:
        grade = "B"
    elif average_marks[i] >= 60:
        grade = "C"
    elif average_marks[i] >= 50:
        grade = "D"
    elif average_marks[i] >= 40:
        grade = "E"
    else:
        grade = "F"

    print("Grade:", grade)

    if passed[i]:
        print("result: Passed")
    else:
        print("result: Failed")

    print("-"*35)   

print("\nSUBJECT AVERAGES")
for i in range(len(subjects)):
    print(subjects[i],":", round(subject_averages[i], 2))
    print("highest marks:",highest)
    print("lowest marks:",lowest)
    print("top student:", student_names[top])
    print("passed students:", student_names[passed])
    print("failed students:", student_names[failed])
    print("class average", np.mean (students))
    print("sorted average marks:", sorted)
    print("standard deviation of each subject:", std_dev)
    print("subject averages above 50:", above50)
    print("second highest average:", second_highest)

# generate random marks for 100 students
rng=np.random.default_rng(seed=42)
marks=rng.integers(0,101,size=(100,3))  
print("students marks:",marks)  

