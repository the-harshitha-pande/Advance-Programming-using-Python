# #custom iterator- ERROR CODE
# class counter:
#     def __init__(self,start,end):
#         self.current = start
#         self.end = end

#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.current <= self.end:
#             value=self.current
#             self.current+=1
#             return value
#         raise StopIteration
# counter = counter(1,5)
# #number iterable object
# #counter iterator object
# print("with iterable object using loop:")
# for number in counter:
#     print(number)

# print("using next () insted of loop")
# print(next(counter))
# print(next(counter))
# print(next(counter))

#loop already traversed the values then trying to use next to manually fetch but 
#since already traversed there is error now 

#custom iterator - NO ERROR CODE
class counter:
    def __init__(self,start,end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self
    def __next__(self):
        if self.current <= self.end:
            value=self.current
            self.current+=1
            return value
        raise StopIteration
counter = counter(1,5)
#number iterable object
#counter iterator object

print("using next () insted of loop")
print(next(counter))
print(next(counter))
print(next(counter))

print("with iterable object using loop:")
for number in counter:
    print(number)

#GENERATOR
def counter(start, end):
    for i in range(start, end+1):
        yield i
for number in counter(1,5):
    print(number)

#generator and lazy evaluation-
def numbers():
    print("starting generator\n")
    for i in range(1,4):
        print("producing:" ,i)
        yield i
print("creating genertor:")
g=numbers()

print("generator created")
print("requenting firstvalue")
print(next(g))

print("\n requesting second value")
print(next(g))

#a server has millions of log records
def read_log(logs):
    for log in logs:
        yield log
def extract_status(logs):
    for log in logs:
        timestamp, user_id, status = log.split(",")
        yield timestamp, user_id, int(status)

def filter_errors(records):
    for timestamp, user_id, status in records:
        if status >=400:
            yield timestamp, user_id, status

logs=["10:01,U101,200","10:02,U102,404","10:03,U103,404"]
data=read_log(logs)
data=extract_status(data)
errors= filter_errors(data)
count=0
for error in errors:
    print(error)
    count+=1
print("total error",count)

#given a sentance , count how many times each word occur
from collections import Counter

sentence="python data science python machine learning data python"
words = sentence.split()
frequency=Counter(words)
print("frequency of words:", frequency)
print("display the most common words:",frequency.most_common(2))
print("display the most common words:",frequency.most_common(1))
print("display the most common words:",frequency.most_common(3))


#GROUP STUDENT ACCORDING TO THEIR DEPATMENT
from collections import defaultdict
students = [("Anita","cse"),("rahul","ece"),("priya","cse"),("arjun","isc")]
departments = defaultdict(list)
for name, department in students:
    departments[department].append(name)
for department , names in departments.items():
    print(department,":",names)

#implement a queue for students waiting for lab computer
from collections import deque
students = deque(["siddrath","ullas","priya"])
students.append("triveni")
print("queue:", students)
student = students.popleft()
students.appendleft("basavanna")

print("processing:", student)
student=students.pop()
print("remaining students:",students)

#find the product of all the numbers in the list
from functools import reduce
numbers=[2,3,4,5]
result=reduce(lambda x,y:x*y,numbers)

print("product",result)

#partial():
#create a function to calculate the final price
from functools import partial
def calculate_price(price,tax_rate):
    return price+(price*tax_rate/100)
gst_18=partial(calculate_price,tax_rate=18)

print("laptop price:",gst_18(50000))
print("mobile price:",gst_18(20000))

#generate serial number starting frm 100
from itertools import count
serial= count(100)
for i in range (5):
    print(next(serial))

#cycle through three traffic light states #cycle-
from itertools import cycle    
lights=cycle(["red","green","yellow"])
for i in range(8):
    print(next(lights))

#combine multiple lists into single sequence #chain-connect multiple containers
from itertools import chain  
cse=["suresh","mahesh"]
ece=["harish","ramesh"]
ise=["reena","teena"]

students= chain(cse,ece,ise)
for student in students:
    print(student)

#three students need to be selected from a group of 4
from itertools import combinations
students=["sinchana","ankit","chirant","vishwash"]
groups=combinations(students, 3)
for group in groups:
    print(group)

#generate different arrangments of three students
from itertools import permutations
students=["A","B","C"]
for arrangment in permutations(students):
    print(arrangment)

#generate all possible combinations of size and colours
from itertools import product
sizes=["S","M","L"]
colours=["RED","BLUE"]
for item in product(sizes,colours):
    print(item)

#math
#radian default degree to convert to radian
#euclidean (best when data is n<2)
import math
x1,y1=2,3
x2,y2=7,9
distance=math.sqrt((x2-x1)**2+(y2-y1)**2)
print("distance",distance)

#manhatton- city block
import math
x1,y1=2,3
x2,y2=7,9
distance=(abs(x2-x1)+abs(y2-y1))
print("distance",distance)

#chessboard- minkowski(check) (best n>2)
import math
x1,y1=2,3
x2,y2=7,9
distance1=math.sqrt((x2-x1)**2+(y2-y1)**2)
distance2=(abs(x2-x1)+abs(y2-y1))
print("distance",distance1)
print("distance",distance2)

import math
a=16
b=20
num=7.9
print(f"power of{a}^{b}",pow(a,b))
print("gcd:",math.gcd(a,b))
print("lcm:",math.lcm(a,b))

#log base e
x=200
print(math.log(x))
print(math.log(100,10))
print(math.log(100,2))

print(math.radians(90))
print(math.radians(45))
print(math.radians(100))
