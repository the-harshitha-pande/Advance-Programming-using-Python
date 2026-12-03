# #introspection method
# type()
# id()
# help()
# callable()

# class student:
#     name = "sudhi"
#     def display():
#         pass
# student = student()
# field = input("enter attribute name:")
# value = input("enter attribute value:")
# setattr(student, field, value)
# print("updated value:",getattr(student, field))
# print(f"student has attribute {field}:",hasattr(student, field))

# for i in dir(student):
#     if not i.startswith("__"):
#         print("",i)

# #delete the attribute from the same objecct
# if hasattr(student, field):
#     delattr(student, field)
#     print(f"Attribute '{field}' deleted successfully.")
# print(f"student has attribute {field}:",hasattr(student, field))

# #using dir()
# class student:
#     name = "sudhi"
#     def display():
#         pass
# student = student()
# field = input("enter attribute name:")
# value = input("enter attribute value:")
# setattr(student, field, value)
# print("updated value:",getattr(student, field))
# print(f"student has attribute {field}:",hasattr(student, field))

# for i in dir(student):
#     if not i.startswith("__"):
#         print("",i)

# #delete the attribute from the same objecct
# if hasattr(student, field):
#     delattr(student, field)
#     print(f"Attribute '{field}' deleted successfully.")
# print(f"student has attribute {field}:",hasattr(student, field))
# print(dir(student))

# for attribute in dir(student):
#     if not attribute()
#display only methods with dendrons

# a=[10,20,30]
# b=a
# c=[10,20,30]

# print("id of a :",id(a))
# print("id of b:",id(b))
# print("id of c :",id(c))
# print("a and b are the same objects:",a is b)
# print("a and c are the same obj:",a is c)
# print("a and c have same identity:",id(a)==id(c))
# print("a and c have same constraints:",a==c)

# class pets: pass
# class dog(pets): pass
# print(issubclass(dog, pets))
# print(isinstance(dog,pets))
# #try changing position pf pets and dog 

# print(issubclass(pets,dog))
# print(isinstance(pets,dog))

# class pets: pass
# class dog(pets): pass
# print(issubclass(dog, pets))
# print(isinstance(dog,pets))
# x=True
# print(isinstance(dog, pets))

# class student:
#     name = "sudhi"
#     def display():
#         pass
# print(callable(student))
# print(callable(student.name))

# #help()
# import math
# help(math.sqrt)
# help(math.trunc)

# #local and global
# x=20
# def use_value():
#     x_local=30
#     print("local"in locals())
#     print("global" in globals())
# use_value()


# #unit 3
# with open("large.txt", "w", encoding="utf-8") as file:
#     file.write("Record 101: Sudhi\n")
#     file.write("Record 102: Rahul\n")
#     file.write("Record 103: Priya\n")
#     file.write("Record 104: Anu\n")

# print("Records added successfully.")
# #searching using line by line search
# search_id = input ("enter record id:").strip()
# found = False
# with open ("large.txt","r", encoding="utf-8")as file:
#     for line in file:
#         line= line.strip()
#         #extract the record id
#         record_id=line.split(":")[0].split()[1]
#         if record_id == search_id:
#             print("record found:",record_id)
#             found=True
#             break
# if not found :
#     print("record not found")

#encoding n decoding
# text = "hello ನಮಸ್ಕಾರ"
# encoded_text = text.encode("utf-8")
# print(encoded_text)
# print(encoded_text.decode("utf-8"))

# with open("output.txt","w",encoding="utf-8",buffering=4096)as file:
#     for i in range(1001):
#         file.write(f"student record{i+1}\n")
#     print("buffer flushing", file.flush)
# print("records written successfully")

# #binary, text type of files
# data = bytes([65,66,67,68,69])
# with open("student.bin","wb") as file:
#     file.write(data)
# print("binary data written successfully")

# with open ("student.bin","rb") as file:
#     data = file.read()
# print(data)
# print("number of bytes:",len(data))

# #byte streams in python
# data = bytes([65,66,67,68])
# print("bytes:",data)
# # data[0]=90 #error
# # print("modified bbytes",mutable_data)
# mutable_dataarray = bytearray([65,66,67])
# mutable_dataarray[0]= 90
# print("modified bytearray:",mutable_dataarray)
# print("as text:",mutable_dataarray.decode("ascii"))

# from io import BytesIO
# stream = BytesIO()
# stream.write(b"hello mca")
# print("position after writing :", stream.tell())
# stream.seek(0)
# data = stream.read()
# print("data:",data)
# print("getvalue():",stream.getvalue())
# print("as text:", data.decode("utf-8"))

import pickle
import os
filename="student_records.pkl"
def load_records():
    if os.path.exists(filename):
        with open(filename, "rb") as file:
            return pickle.load(file)
    return[]
def save_records(records):
    with open(filename,"wb") as file:
        pickle.dump(records,file)
def add_student(records):
    roll_no=input("enter roll number:").strip()
    if any(s["roll no"]==roll_no for s in records):
        print("roll no already exists")
        return
    name=input("enter name:").strip()
    marks=float(input("enter marks:"))
    records.append({"roll_no":roll_no,"name":name,"marks":marks})
    print("students record saved")
def display_student(records):
    if not records:
        print("no records available")
        return
    for student in records:
        print(student)
def search_student(records):
    roll_no=input("enter roll number to search:").strip()
    for student in records:
        if student["roll_no"] == roll_no:
            print("record found",student)
            return
    print("student not found")

records=load_records()
while True:
    print("\n1. add sstudent")
    print("\n2. display students")
    print("3. search student")
    print("4. exit")

    choice=input("enter choice:").strip()
    if choice =="1":
        add_student(records)
    elif choice =="2":
        display_student(records)
    elif choice =="3":
        search_student(records)
    elif choice =="4":
        print("exit prg")
        break
    else:
        print("invalid choice")
