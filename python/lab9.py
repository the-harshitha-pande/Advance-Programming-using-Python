def make_multiplier(factor):
    def multiplier(number):# inner function(the closure-ment to store temporary value)
        return number * factor# it rembers the factor from outer scope
    return multiplier #return the function object
#create two distinct closure instance
double=make_multiplier(2)
triple=make_multiplier(3)
print("double:",double)
print("triple:",triple)
print("double:",double(5))
print("triple:",triple(5))
#inspect these hidden memory
print("inspect the double memory:", double.__closure__[0].cell_contents)
print("inspect the double memory:", triple.__closure__[0].cell_contents)

#building a decorator manually


#decorator with function arguments
def decorator(function):
    def wrapper(a,b):
        print("addition started")
        result=function(a,b)
        print("additiono completed")
        return result
    return wrapper
@decorator
def add(a,b):
    return a+b
print(add(10,2))

import time
def timer(function):
    def wrapper(*args, **kwargs):
        start = time.time()
        result= function(*args, **kwargs)
        end=time.time()
        print("execution time:",end-start,"seconds")
        return result
    return wrapper

@timer
def calculate_sum():
    total=0
    for i in range(1000000):
        total+=i
    return total
print("result:",calculate_sum())

#banking application requires1.authentication , 2. logging create 2 decorator
def authenticate(function):
    def wrapper(user,*args,**kwargs):
        if user=="admin":
            return function(user,*args,**kwargs)
        print("authentication failed")
    return wrapper
def log(function):
    def wrapp(*args,**kwargs):
        print("tansaction started")
    return wrapp

@authenticate
@log
def transfer(user, amount):
    print("transfered ", amount)
transfer("admin",5000)
transfer("student",5000)

from functools import wraps
def retry(times):
    def decorator(function):
        @wraps(function)
        def wrapper (*args,**kwargs):
            for attempt in range(1,times+1):
                try:
                    return function(*args,**kwargs)
                except Exception as e:
                    print("attempt",attempt,"failed",e)
                print("all attempts failed")
            return wrapper
        return decorator
@retry(3)
def connect_server():
    print("connecting to server...")
    raise ConnectionError("server Unavailable")
connect_server()


