import math
def add(a,b):
    return a+b
def subract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        raise ValueError("denominaator cant be zero")
    return a/b
def power(a,b):
    return math.pow(a,b)
def square_root(a):
    if a<0:
        return "invalid input"
    return math.sqrt(a)