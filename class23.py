# #Handling  invalid Json
# import json
# text='{"name": "John", age: 30, "city": "New York"}'
# try:
#     data = json.loads(text)
#     print(data)
# except json.JSONDecodeError as e:
#     print(f"Invalid JSON: {e}")



#CSV=structured data in tabular form, with rows and columns. Each row represents a record, and each column represents a field within that record. CSV files are commonly used for data exchange between different applications and platforms.
#col=attribute,values=tuples
#function=csv.reader(),csv.writer(),csv.DictReader(),csv.DictWriter()
#end of row is consider new line

import csv
students=[["rollno","name","marks"],[1,"anu",90]]
with open("result.csv","w",newline="",encoding="utf-8") as file:
    data=csv.writer(file)

with open("result.csv","r",newline="",encoding="utf-8") as file:
    data=csv.reader(file)
    header=next(data)
    for r in data:
        rollno=r[0]
        name=r[1]
        total=int(r[2])

        print(name)
#existing csv first add the col total and add the calculated value to that columns
with open("result.csv","w",newline="",encoding="utf-8") as file:
    data=csv.writer(file)
    data=csv.writerows([3,"g",99])

student=[1,"anu",90]
fields=["rollno","name","marks"]
with open("result1.csv","w",newline="",encoding="utf-8") as file:
    writer=csv.DictWriter(file,fieldnames=fields)
    writer.writeheader()
    writer.writerows(student)
with open("result1.csv","r",newline="",encoding="utf-8") as file:
    data=csv.DictReader(file)
    for i in data:
        marks=i["marks"]
        if marks>90:
           print(i["rollno"],i["name"])
#---------------------------------JSON CSV-----------------------------------------

#Data Preprocessing
#problems
#missing values
# duplicate records
# invalid numbers
# out of range marks
# incosistence case,apply upper() or lower()
# missing col

# import csv 
# import json
# students=[[]]
# fields=[]
# with 
# writer=csv.DictWriter
# writerows

# cleaned_student=[]
# seen_roll_numbers=set()
# with open("r")
# :reader=csv.DictReader()
# for 
# rollno=(row["rollno"])or"").strip()
# if not roll_no or not name:
#     continue
# if rollno in seen_roll_numbers:
#     print("duplicate")
#     continue