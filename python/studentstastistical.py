#A university wants to analyze the marks of students using Python's statistics module
import statistics
marks=list(
    map(int,input("enter marks separated by spaces:").split())
)
print("\n--Statistical Analysis")
print("Mean",statistics.mean(marks))
print("Median",statistics.median(marks))
print("Mode",statistics.mode(marks))
print("standard Deviation:",statistics.stdev(marks))

