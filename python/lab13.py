#copy a file
import shutil
shutil.copy("attendance.txt","marks_backup.txt")
shutil.copy2("errorInfo.txt","marks_errorInfo.txt")
print("file copied successfully")
#output:file copied successfully

#copy a complete directory
import shutil
shutil.copytree("College","MCA_Records_Backup",dirs_exist_ok=True)
print("Directory copied successfully")
#o/p: Directory copied successfully

# #move a file
# import shutil
# shutil.move("large.txt","MCA_Records_Backup")#large.txt
# print("file moved successfully")
# #o/p: file moved successfully

#check disk usage
import shutil
total, used, free=shutil.disk_usage(".")
print("total space:",round(total/(1024 ** 3),2),"GB")
print("used space:",round(used/(1024 ** 3),2),"GB")
print("free space:",round(free/(1024 ** 3),2),"GB")
#o/p: total space: 237.47 GB
#     used space: 202.36 GB
#     free space: 35.11 GB

#check disk usage
import os
import shutil
folder = "MCA_Records_Backup"
if os.path.exists(folder):
    shutil.rmtree(folder)
    print("removes directory tree recursively")
else:
    print(f"the folder '{folder}' does not exist.")
#o/p: removes directory tree recursively

#find all the text file
import glob
files=glob.glob("*.txt")
for file in files:
    print(file)
#o/p: 
# attendance.txt
# errorInfo.txt
# marks_backup.txt
# marks_errorInfo.txt
# myProgramlog.txt
# output.txt
# student_records.txt   

#find all csv files in a directory
import glob
for file in glob.glob("college/report/*.csv"):
    print(file)
#o/p: college/report\rep.csv

#search recursively
import glob
for file in glob.glob("college/student/*.txt",recursive=True):
    print(file)
#o/p:college/student\text1.txt
#    college/student\text2.txt

# #the same kind of search can be written with pathlib
# from pathlib import Path
# for file in Path("college/student")
#  lb("*.txt"):
#     print(file)


#directory traversal
#Traversing directories using os.walk()

import os
for root, dirs, files in os.walk("College"):
    print("\nDirectory:",root)
    for directory in dirs:
        print("subdirectory:",directory)
    for file in files:
        print("files:",file)

#o/p:
# Directory: College
# subdirectory: report
# subdirectory: student

# Directory: College\report
# files: rep.csv
# files: rp.jpge

# Directory: College\student
# files: text1.txt
# files: text2.txt

#find all python files recursively
import os
for root, dirs, files in os.walk("College"):
    for file in files:
        if file.endswith(".txt"):
            print(os.path.join(root,file))

#o/p: 
# College\student\text1.txt
# College\student\text2.txt

#calculate the total size of the file
import os
total_size=0
for root, dirs, files in os.walk("College"):
    for file in files:
        path=os.path.join(root, file)
        try:
            total_size += os.path.getsize(path)
        except OSError:
            print("could not access:",path)
print("total size:",total_size,"bytes")

#o/p: total size: 0 bytes

#JSON N CSV 
#using json.dumps() and json.loads()
import json
student={"name": "Lavanya","marks":90,"passed":True}
json_text=json.dumps(student)
print("JSON data:",json_text)

restored_student= json.loads(json_text) #deserialization
print("student name:",restored_student["name"])
print("marks:",restored_student["marks"])

#o/p: JSON data: {"name": "Lavanya", "marks": 90, "passed": true}
# student name: Lavanya
# marks: 90

#data is no where stored its volatile

#writing json to a file and reading back(the result r stored here)
import json
student = {"roll_no":102,"name":"ravi","marks":[80,85,90]}
#write json to a file
with open ("student.json","w",encoding="utf-8")as file:
    json.dump(student, file, indent=4)
print("student data saved")

#o/p: student data saved

#read json from the file
with open("student.json","r",encoding="utf-8")as file:
    data=json.load(file)
print("student:",data["name"])
print("total marks:",sum(data["marks"]))

#o/p: student: ravi
#total marks: 255

#handling invalid json
import json
text ='{"name":"Anu","marks":90}'
try:
    data=json.loads(text)
    print(data)
except json.JSONDecodeError as error:
    print("Invalid JSON:",error)
#o/p : without exception
#{'name': 'Anu', 'marks': 90}

import json
text ='{"name":"Anu",marks:90}'
try:
    data=json.loads(text)
    print(data)
except json.JSONDecodeError as error:
    print("Invalid JSON:",error)
#o/p: with exception 
#{'name': 'Anu', 'marks': 90}
# Invalid JSON: Expecting property name enclosed in double quotes: line 1 column 15 (char 14)

# #update the existing JSON file
# import json
# filename = "student_report.json"
# with open(filename,"r", encoding="utf-8")as file:
#     students=json.load(file)
#     python_marks= float(student["python_marks"])
#     dbms_marks= float(student["dbms_marks"])
#     student["total"]=python_marks + dbms_marks
#     student["average"]=student["total"]/2
# with open ("student_project","w",encoding="utf-8") as file:
#     json.dump(students,file,indent=4)
# print("existing json file updated")



#writing student records
import csv
students=[
   [ "rollno","name","python_marks","dbms_marks"],
   [101,"anu",90,85],
   [102,"ravi",70,40],

]

# Write data to CSV file
with open("result.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(students)

# Read data from CSV file
with open("result.csv", "r", newline="", encoding="utf-8") as file:
    reader1 = csv.reader(file)
    for row in reader1:
        print(row)

print("CSV file created")
#o/p:['rollno', 'name', 'python_marks', 'dbms_marks']
# ['101', 'anu', '90', '85']
# ['102', 'ravi', '70', '40']
#  CSV file created

#updating col in csv

import csv
filename = "result.csv"
with open(filename, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    students = list(reader)
    fields = reader.fieldnames.copy()
print("CSV columns:", fields)
for col in ["Total", "Average"]:
    if col not in fields:
        fields.append(col)
for student in students:
    python_marks = float(student["python_marks"])
    dbms_marks = float(student["dbms_marks"])
    total = python_marks + dbms_marks
    average = total / 2
    student["Total"] = total
    student["Average"] = average

with open(filename, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(students)

print("Existing CSV updated successfully")

#o/p:Existing CSV updated successfully
#rollno,name,python_marks,dbms_marks,Total,Average
# 101,anu,90,85,175.0,87.5
# 102,ravi,70,40,110.0,55.0

import csv
import json
students=[
    {"rollno":101,"name":"anshi","python_marks":90,"dbms_marks":50},
    {"rollno":102,"name":"anurod","python_marks":80,"dbms_marks":70},
    {"rollno":103,"name":"anu","python_marks":"","dbms_marks":70},
    {"rollno":103,"name":"anu","python_marks":90,"dbms_marks":50}

]
fields = ["rollno","name","python_marks","dbms_marks"]
with open("student_report.csv","w",newline="")