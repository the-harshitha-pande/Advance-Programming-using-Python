from student_project.student_result import calculate_total
from student_project.student_result import calculate_percentage
from student_project.student_result import calculate_grade

n=int(input("enter number of subjects:"))
marks=[]
for i in range(n):
    mark= float(input(f"enter marks for subject{i+1}:" ))
    marks.append(mark)

total=calculate_total(marks)
percentage=calculate_percentage(marks)
grade=calculate_grade(percentage)
print("\n------student result------")
print("marks:",marks)
print("total:",total)
print("percenage:",round(percentage,2))
print("grade:",grade)