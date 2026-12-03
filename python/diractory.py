# #diractory handling
# a diractory is a location in a file system that contains file 

# module:
# OS
# os.path
# pathlib
# shutil
# glob
# diractory traversal

# function
# os.getcwd()
# os.chdir(path)
# os.listdir(path)
# os.mkdir()
# os.makedirs()
# os.rmdir()
# os.rename(src, dst)
# os.walk()
# os.path.exists()

# #display the current working directory
# import os
# print("current directory:",os.getcwd())

# #create and list a directory
# import os
# folder="college"
# if not os.path.exists(folder):
#     os.mkdir(folder)
#     print("directory created")
# else:
#     print("directory alreaady exists ")
# print("directory contnts:",os.listdir(folder))

# #remove directory
# import os
# folder="college"
# if os.path.exists(folder):
#     os.rmdir(folder)
#     print("folder removed")

# output:directory contnts: ['stu.py']
# Traceback (most recent call last):
#   File "c:\python\diractory.py", line 41, in <module>
#     os.rmdir(folder)
#     ~~~~~~~~^^^^^^^^
# OSError: [WinError 145] The directory is not empty: 'college'

# #create nested directory
# import os
# os.makedirs("college/MCA/Semester1", exist_ok=True)
# print(os.walk("Python"))
# print("nested directory created")

# #rename a directory
# import os
# if os.path.isdir("college"):
#     os.rename("college", "newrecord")
#     print("directory renamed")
# else:
#     print("old directory do not exists")

# import os
# folder="college"
# if not os.path.exists(folder):
#     os.mkdir(folder)
#     print("directory created")
# os.makedirs("college/student",exist_ok=True)
# os.makedirs("college/report",exist_ok=True)

# import os
# root_path='College'
# print(f"Walking through directory tree starting at:{root_path}\n")
# for dirpath,dirname,filenames in os.walk(root_path):
#     print(f"Current Directory Path:{dirpath}")
#     print(f"Subdirectories inside it:{dirname}")
#     print(f"Files inside it:{filenames}")
#     print("-"*40)

# output:Walking through directory tree starting at:College

# Current Directory Path:College
# Subdirectories inside it:['report', 'student']
# Files inside it:[]
# ----------------------------------------
# Current Directory Path:College\report
# Subdirectories inside it:[]
# Files inside it:['rep.csv', 'rp.jpge']
# ----------------------------------------
# Current Directory Path:College\student
# Subdirectories inside it:[]
# Files inside it:['text1.txt', 'text2.txt']
# ----------------------------------------

# #working with a file path
# import os
# path=os.path.join("amrita","mca","marks.csv")
# if os.makedirs(path, exist_ok=True):
#     print("path created")
# print("path:",path)
# print("filename:",os.path.basename(path))
# print("directory:",os.path.dirname(path))
# print("extenshion:",os.path.splitext(path))
# print("absolute path:",os.path.abspath(path))

# import os
# path=os.path.join("amrita","mca","marks.csv")
# if os.makedirs(path, exist_ok=True):
#     print("path created")
# print("path:",path)
# print("filename:",os.path.basename(path))
# print("directory:",os.path.dirname(path))
# print("extenshion:",os.path.splitext(path)[1])
# print("extenshion:",os.path.splitext(path)[0])
# print("extenshion:",os.path.splitext(path))
# print("absolute path:",os.path.abspath(path))

# path="amrita"
# if os.path.isfile(path):
#     print("is file")
# elif os.path.isdir(path):
#     print("it is directory")
# else:
#     print("no")

# path="marks.csv"
# if os.path.isfile(path):
#     print("is file")
# elif os.path.isdir(path):
#     print("it is directory")
# else:
#     print("no")

# from pathlib import Path
# folder = Path("mca_projects")
# folder.mkdir(exist_ok=True)
# print("folder:",folder)
# print("exists:",folder.exists())
# print("is directory:",folder.is_dir())
# print("is file:",folder.is_file())
# print("home directory:",folder.home())
# print("current directory:",folder.cwd())
# print("absolute path:",folder.resolve())

# from pathlib import Path
# file=Path("college/mca/marks.csv.png")
# print("file:",file)
# print("filename:",file.name)
# print("file extenshion:",file.suffix)
# print("multiple file extenshion:",file.suffixes)
# print("immidate directory:",file.parent)
# print("next immidate directory:",file.parent.parent)


from pathlib import Path
folder=Path("college/student")
for item in folder.glob("*.txt"):
    print("matching pat with dir:",item.name)
print("\nlists specific directory:")
for item in folder.glob("*"):
    print(item.name)

folder=Path("mac_project")
for item in folder.rglob("*"):
    print(item)