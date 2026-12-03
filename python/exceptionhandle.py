
try:
    print(x)
except:
    print("an exception occured")

#with a value assigned to x
x=2
try:
    print(x)
except:
    print("an error occured")

a=int(input("enter value to a"))
b=int(input("enter value to b"))
print(a/b)

# if b is zero how would u handle
a = int(input("Enter value for a: "))
b = int(input("Enter value for b: "))
try:
    print(a / b)
except ZeroDivisionError:
    print("Cannot divide by zero.")

#if b is string how u wil handle
try:
    a = int(input("Enter value for a: "))
    b = int(input("Enter value for b: "))
    print(a / b)
except ValueError:
    print("Please enter numbers only.")


#if b is not integer
try:
    a = int(input("Enter value for a: "))
    b = int(input("Enter value for b: "))
    if b == 0:
        print("Cannot divide by zero.")
    else:
        print(a / b)
except ValueError:
    print("b must be an integer.")

#multiple commands
try:
    a=int(input("enter first number:"))
    b=int(input("enter second number:"))
    print("result =" ,a/b)
except ValueError:
    print("please enter valid integer value")
except ZeroDivisionError:
    print("cannot divide by zero")

#multiple commmands - naming error
try:
    print(x)
except NameError:
    print("variable x is not defined")
except:
    print("something went wrong")

#handle multiple exception as single exception by comma
try :
    number = int(input("enter a number"))
    result = 100 / number
    print(result)
except(ValueError, ZeroDivisionError) as error:
    print("error:",error)

#else keyword to define a block of code to be executed
#if no errors were raised
try:
    print("Hello")
except:
    print("something went wrong")
else:
    print("ntg went wrong")

#multiple commands - else blockk
try:
    a=int(input("enter first number:"))
    b=int(input("enter second number:"))
    result =a/b
except ValueError:
    print("please enter valid integer value")
except ZeroDivisionError:
    print("cannot divide by zero")
else:
    print("result=",result)

#using existing file test error
try:
    f=open("student_records.txt")
    try:
        f.write("Lorum Isopum")
    except:
        print("something went wrong writing to file")
    finally:
        f.close()
except:
    print("something went wrong when opening file")

#using non-existing file
try:
    f=open("student.txt")
    try:
        f.write("Lorum Isopum")
    except:
        print("something went wrong writing to file")
    finally:
        f.close()
except:
    print("something went wrong when opening file")

#mode not matching 
try:
    f=open("student_records.txt","r")
    try:
        f.write("Lorum Isopum")
    except:
        print("something went wrong writing to file")
    finally:
        f.close()
except:
    print("something went wrong when opening file")

#mode matching 
try:
    f=open("student_records.txt","w")
    try:
        f.write("Lorum Isopum")
    except:
        print("something went wrong writing to file")
    finally:
        f.close()
except:
    print("something went wrong when opening file")

#raise- explicitly raising exception
age=int(input("enter age:"))
if age <0:
    raise ValueError("age cannot be negative")
print("age=",age)

#raise exception if marks are not between 0 and 100
marks = int(input("enter marks:"))
if marks < 0 or marks >100:
    raise ValueError("marks must be between 0 and 100")

#assert statement
age = 20
assert age>=18
print("elegiable")

#with empty list 
def calculate_average(marks):
    assert len(marks)>0 , "marks list cannot be empty"
    return sum(marks)/len(marks)
marks=[]
print("average marks :",calculate_average(marks))

#user defined exception
class InvalidMarksError(Exception):
    pass
marks = int(input("enter marks:"))
try:
    if marks <0 or marks >100:
        raise InvalidMarksError("marks must be between 0 to 100")
    print("marks accepted:",marks)
except InvalidMarksError as error:
    print("error:" ,error)

