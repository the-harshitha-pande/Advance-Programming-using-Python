with open("student_records.txt","w") as file:
    n=int(input("enter number of students"))
    for i in range(n):
        roll=input("enter roll number")
        name=input("enter name:")
        course=input("enter course")
        marks=input("enter marks:")

        file.write(f"{roll},{name},{course},{marks}\n")

#reading students records from the file
print("\n Students records:")
with open("Student_records.txt","r") as file:
    for line in file:
        roll, name, course, marks = line.strip().split(",")
        print("\n Roll Number :",roll)
        print("Name:",name)
        print("course:",course)
        print("marks:",marks)

#searching a student in the file
roll_search = input("enter roll number to be searched")
with open("student_records.txt", "r") as file:
    for line in file:
        roll, name, course, marks= line.strip().split(",")
        if roll == roll_search:
            print("\n student found")
            print("rollnumber:",roll)
            print("name:",name)
            print("course:",course)
            print("marks:",marks)
            break
    else:
        print("student not found")

#copy one file to another
with open("student_records.txt","r") as source:
    content = source.read()

with open("student_records.txt","w") as destination:
    destination.write(content)
print("backup created successfully")