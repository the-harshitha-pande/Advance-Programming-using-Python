# #os.path vs pathlib
# # join 
# # exists
# # name
# # splitext
# # useful exisiting code  ,read in new python prg

# #shutil module it supports file operations like copy, move, delete, etc. It is a higher-level interface for file operations compared to os module.
# # function=shutil.copy2()(copy with metadata modified version and original version is method),.copy()(copy without metadata),.copytree(),.move(),.rmtree(),.disk_usage()
# from glob import glob
# from pathlib import Path
# import shutil
# import shutil
# shutil.copy2("image.jpg","copy_image2.jpg") #copy with metadata
# shutil.copy("image.jpg","copy_image3.jpg") #copy without metadata

# shutil.copytree("source_folder","destination_folder") #copy entire folder and its contents
# shutil.move("source_file.txt","destination_folder") #move file to a different location,if the source is already in the destination folder, it will override and will not create a new file,if the source is not in the destination folder, it will move the file to the destination folder and create a new file with the same name
# shutil.rmtree("folder_to_delete") #delete entire folder and its contents


# total,used,free=shutil.disk_usage('.')
# print(f"Total: {total}, Used: {used}, Free: {free}")
# print("total space",round(total / (1024**3), 2), "GB")
# print("used space",round(used / (1024**3), 2), "GB")
# print("free space",round(free / (1024**3), 2), "GB")

# import os
# import shutil
# #to delete folder
# folder="Newrecord"
# if os.path.exists(folder):
#     shutil.rmtree(folder)
#     print(f"Folder '{folder}' deleted successfully.")
# else:
#     print(f"Folder '{folder}' does not exist.")

# #glob module if find files and directories using wildcard pattern(*,?,[abc],[0-9],**)

# files = glob.glob("*.txt")  # Find all .txt files in the current directory
# for file in files:
#     print(file)
# #find all csv
# for file in glob.glob("*.csv"):
#     print(file)
# #find recursively
# for file in glob.glob("APP/**/*.py", recursive=True):
#     print(file)

# #rglob
# for file in Path("APP").rglob("*.py"):
#     print(file)


# #directory traversal
# for root,dirs,files in os.walk("APP"):
#     print(f"Root: {root}")
#     for d in dirs:
#        print(f"Directories: {d}")
#        for f in files:
#            print(f"Files: {f}")


#count all files in a directory tree
import os
count=0
for root, dirs, files in os.walk("LabPortion"):
    count += len(files)
print(f"Total number of files: {count}")


#join which ends with py
for root, dirs, files in os.walk("LabPortion"):
    for f in files:
        if f.endswith(".py"):
            print(os.path.join(root, f))
#os.path.getsize(path)
for root, dirs, files in os.walk("LabPortion"):
    for f in files:
        if f.endswith(".py"):
            file_path = os.path.join(root, f)
            print(f"{file_path}: {os.path.getsize(file_path)} bytes")

#comparision of directory search techniques

#json ,values stored in key value pair, it is a lightweight data interchange format, it is easy for humans to read and write, and easy for machines to parse and generate. It is language independent, but uses conventions that are familiar to programmers of the C-family of languages, including C, C++, C#, Java, JavaScript, Perl, Python, and many others. These properties make JSON an ideal data-interchange language.
#json and csv are structured data formats, but they have different characteristics and use cases. JSON is more flexible and can represent complex nested structures, while CSV is simpler and better suited for tabular data. JSON is widely used in web applications and APIs, while CSV is commonly used for data exchange between spreadsheets and databases.
#features json vs csv
#1. Structure: JSON supports nested structures, while CSV is flat and tabular.
#2. Data Types: JSON supports various data types (strings, numbers, booleans, arrays, objects), while CSV treats all data as strings.
#3. Readability: JSON is more human-readable, while CSV is simpler and easier to read for tabular data.
#4. Use Cases: JSON is commonly used in web applications and APIs, while CSV is often used for data exchange between spreadsheets and databases.
#5. File Size: JSON files can be larger due to their structure, while CSV files are typically smaller and more compact.
#6. Parsing: JSON requires a parser to read and write, while CSV can be read and written using simple text processing.
#7. Application: JSON is suitable for complex data structures and hierarchical data, while CSV is ideal for simple tabular data and spreadsheets.


#json type object object,array,string,number,boolean(lower case),null
#example of json object
# import json

# data = {
#     "name": "John",
#     "age": 30,
#     "city": "New York"
# }

# json_string = json.dumps(data)
# print(json_string)
# #example of json array
# data_array = [
#     {
#         "name": "John",
#         "age": 30,
#         "city": "New York"
#     },
#     {
#         "name": "Jane",
#         "age": 25,
#         "city": "Los Angeles"
#     }
# ]

# json_array_string = json.dumps(data_array)
# print(json_array_string)    

# #example of csv file
# import csv

# with open("data.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["Name", "Age", "City"])
#     writer.writerow(["John", 30, "New York"])
#     writer.writerow(["Jane", 25, "Los Angeles"])


#json funtions
#json.dumps() - Convert Python object to JSON string,from file
#json.loads() - Convert JSON string to Python object,read and write from file
#json.dump() - Write Python object to JSON file
#json.load() - Read JSON file and convert to Python object

#json serailalization and deserialization
#serialization is the process of converting a Python object into a JSON string, while deserialization is the process of converting a JSON string back into a Python object. This allows for easy storage and transmission of data between different systems or programming languages.
import json
student={
    "name": "John",
    "age": 30,
    "city": "New York"
}

#serialization
json_string = json.dumps(student)
print(json_string)
#deserialization
reconstructed_student = json.loads(json_string)
print(reconstructed_student)

#write to json file and reading it back
with open("student.json", "w", encoding="utf-8") as file:#encoding is mandatory to avoid encoding errors, it is used to specify the encoding of the file, it is used to avoid encoding errors when writing non-ASCII characters to a file, it is used to ensure that the file is written in a specific encoding format, it is used to ensure that the file can be read correctly by other programs or systems that may use a different encoding format.
    json.dump(student, file,indent=4) #indent is used to specify the number of spaces to use for indentation in the JSON file, it is used to make the JSON file more readable and easier to understand, it is used to format the JSON data in a way that is visually appealing and easy to navigate, it is used to improve the overall presentation of the JSON file, it is used to enhance the clarity and organization of the JSON data, it is used to create a structured and well-formatted JSON file that can be easily interpreted by humans and machines alike.
#dump is used to write a Python object to a JSON file, it is used to serialize the Python object and convert it into a JSON string, it is used to save the JSON data to a file for later use or sharing with other programs or systems, it is used to persist the data in a structured format that can be easily read and processed by other applications, it is used to facilitate data exchange and interoperability between different programming languages and platforms.
#dumps does not write to a file, it returns a JSON string representation of the Python object, it is used to convert the Python object into a JSON string that can be printed, logged, or transmitted over a network, it is used to create a JSON representation of the data that can be easily shared or stored in memory for further processing, it is used to enable communication and data exchange between different systems or components that may not have direct access to the original Python object.
#dumps and loads are used for converting between Python objects and JSON strings, they are used to facilitate serialization and deserialization of data, they are used to enable seamless data interchange between different programming languages and platforms, they are used to support the storage and retrieval of structured data in a standardized format, they are used to enhance the interoperability and compatibility of applications that rely on JSON for data representation.

with open("student.json", "r", encoding="utf-8") as file:
    data = json.load(file)
    print(data)