# #report generation of log files
import re
from collections import Counter
from datetime import datetime

#compile method- convert string to python obj
log_pattern=re.compile(#captures the message, including spaces, after the 
    r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})"
    r"\s+(INFO|WARNING|ERROR|CRITICAL|DEBUG)\s+(.*)$")

counts=Counter() #key value pairs- check number of repeatation - dictionary
timestamps=[]  #empty list
error_message=[]
total_entries=0
invalid_entries=0

#withopen- context manager
with open("logfile.log","r",encoding="utf-8") as file: #unicode(globally acceptable string) transformation format
    for line_number, line in enumerate(file,start=1):
        line=line.rstrip("\n")
        if not line.strip():
            continue
        match=log_pattern.fullmatch(line)
        if not match:
            invalid_entries+=1
            continue
        timestamp_text=match.group(1)
        level=match.group(2)
        message=match.group(3)

        try:
            timestamp=datetime.strptime(timestamp_text,"%Y-%m-%d %H:%M:%S")
        except ValueError:
            invalid_entries+=1
            continue
        total_entries+=1
        counts[level]+=1
        timestamps.append(timestamp)
        if level in ("ERROR","CRITICAL"):
            error_message.append(f"{timestamp_text}{level}{message}")
with open("log_report.txt","w",encoding="utf-8")as report:
    report.write("APPLICATION LOG ANALYSIS REPORT\n")
    report.write("="* 40 +"\n\n")
    report.write(f"Total valid entries:{total_entries}\n")
    report.write(f"invalid entries:{invalid_entries}\n\n")
    report.write("LOG LEVEL SUMMARY\n")
    report.write("-"*40+"\n")
    for level in ["INFO","WARNING","ERROR","CRTICAL","DEBUG"]:
        report.write(f"{level}:{counts[level]}\n")
    report.write("\n ERROR AND CRITICAL MESSAGE\n")
    report.write("-"*40+"\n")
    if error_message:
        for message in error_message:
            report.write(message+"\n")
    else:
        report.write("NO ERROR OR CRITICAL EVENTS FOUND.\n")
        report.write("\n TIMESTAMP SUMMARY\n")
        report.write("-"*40+"\n")

    if timestamps:
        report.write(f"Earliest timestamp:{min(timestamps)}\n")
        report.write(f"Latest timestamp:{max(timestamps)}\n")
    else:
        report.write("No valid timestamp found.\n")
print("log analysis completed.")
print("Report saved as log_report.txt")

#logfile.log
# 2026-10-24 09:15:23 INFO User login successful: user_id=101
# Invalid log entry
# 2026-10-24 09:16:24 INFO WARNING
# 2026-10-24 09:19:29 INFO ERROR
# 2026/10/24 09:34:12 INFO User login successful: user_id=101
# 2026-10-24 09:35:23 INFO DEBUG
# 2026-10-24 09:36:23 INFO User login successful: user_id=101
# 2026-10-24 09:38:23 INFO User login successful: user_id=101
# 2026-10-24 09:40:23 INFO User login successful: user_id=101
# 2026-10-24 09:41:23 INFO User login successful


#log_report.txt
# APPLICATION LOG ANALYSIS REPORT
# ========================================

# Total valid entries:8
# invalid entries:2

# LOG LEVEL SUMMARY
# ----------------------------------------
# INFO:8
# WARNING:0
# ERROR:0
# CRTICAL:0
# DEBUG:0

#  ERROR AND CRITICAL MESSAGE
# ----------------------------------------
# NO ERROR OR CRITICAL EVENTS FOUND.

#  TIMESTAMP SUMMARY
# ----------------------------------------
# Earliest timestamp:2026-10-24 09:15:23
# Latest timestamp:2026-10-24 09:41:23


# #USING STACK MEMORY :
def fibonacci(n):
    if n<=1:
        return n
    return fibonacci(n-1) +fibonacci(n-2)
print(fibonacci(6))
# PS C:\python> & "C:\Program Files\Python314\python.exe" c:/python/lab14.py
# 8

 #BUILT IN LRU - MEMORIZATION
from functools import lru_cache
@lru_cache(maxsize=None)
def fibonacci(n):
    if n<=1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
n=int(input("enter value of n:"))
for i in range(n):
    print(fibonacci(i))
print("cache information:",fibonacci.cache_info())

#o/p:
#enter value of n:4
# 0
# 1
# 1
# 2
# cache information: CacheInfo(hits=4, misses=4, maxsize=None, currsize=4)

#with out builtin memoization
memo={}
def fibonacci(n):
    if n in memo:
        return memo[n]
    if n<=1:
        return n
    memo[n] = fibonacci(n-1)+ fibonacci(n-2)
    return memo[n]
n=int(input("enter value of n:"))
for i in range(n+1):
    print(fibonacci(i))
print(memo)
#o/p
# enter value of n:4
# 0
# 1
# 1
# 2
# 3
# {2: 1, 3: 2, 4: 3}
# PS C:\python> 


##HASHING

text="python is easy and python is powerful and python has rich libraries "
words=text.lower().split()
#words = text.split()
#get method
freq={}
for word in words:
    freq[word]=freq.get(word,0)+1
print("using loop:\n",freq)

#o/p 
# PS C:\python> & "C:\Program Files\Python314\python.exe" c:/python/lab14.py
# using loop:
#  {'python': 3, 'is': 2, 'easy': 1, 'and': 2, 'powerful': 1, 'has': 1, 'rich': 1, 'libraries': 1}
# PS C:\python> 
#using counter
from collections import Counter
freq = Counter(words)
print("\n Using counter:\n",freq)
print("\n find most frequent word:\n", freq.most_common(2))

#  Using counter:
#  Counter({'python': 3, 'is': 2, 'and': 2, 'easy': 1, 'powerful': 1, 'has': 1, 'rich': 1, 'libraries': 1})

#  find most frequent word:
#  [('python', 3), ('is', 2)]
# PS C:\python> 

#non repeated words
flag=0
print("\nNon-repeating words:")
for word in words:
    if freq[word] == 1:
        print(word)
        flag=1
if not flag:
    print("no Non-repeating words ")

# Non-repeating words:
# easy
# powerful
# has
# rich
# libraries
# PS C:\python> 

#maximum subarray of size k
arr=[2,4,6,8,10]
k=3
max_sum=float('-inf')
for i in range(len(arr) - k + 1):
    current_sum=0
    for j in range(i,i+k):
        current_sum += arr[j]
    max_sum=max(max_sum,current_sum)
print("maximum sum:",max_sum)

#PS C:\python> & "C:\Program Files\Python314\python.exe" c:/python/lab144.py
#maximum sum: 24

arr=[2,4,6,8,10]
k=3
w_sum=sum(arr[:k])
max_sum=w_sum
start_index=0
for i in range(k,len(arr)):
    w_sum = w_sum-arr[i-k]+arr[i]
    if w_sum>max_sum:
        max_sum=w_sum
        start_index=i-k+1
max_subarray=ar[start_index:start_index+k]
print("max sum:",max_sum)
print("elements contributing to maximum sum :"max_subarray)