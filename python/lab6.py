#boxprint
#syntax : boxprint(symbol,width,height)

# def print_box(sym,w,h):
#     for i in range(h):
#         for j in range(w):
#             if i==0 or i==h-1:
#                 print(f"{sym}", end =" ")
#             else:
#                 if j==0 or j==w-1:
#                     print(f"{sym}",end = " ")
#                 else:
#                     print(" ", end = " ")
#         print()
# sym=input("enter symbol:")
# w=int(input("enter width:"))
# h=int(input("enter height:"))
# print_box(sym,w,h)

# for sym,w,h in(sym, w, h):
#     try:
#         print_box(sym,w,h)
#     except Exception as err:
#         print("an expection arrised" +str(err))


#with conditions:
# def boxprint(symbol,width, height):
#     if len(symbol)!=1:
#         raise Exception('symbol must be single character string')
#     if width <=2:
#         raise Exception('width must be greater then 2,')
#     if height <=2:
#         raise Exception('height must be greater then 2,')
#     print(symbol * width)

#     for i in range(height-2):
#         print(symbol +(' ' *(width-2))+symbol)
#     print(symbol*width)
# for sym,w,h in (
#     ('*',4,4),
#     ('0',20,5),
#     ('x',1,3),
#     ('zz',4,4)
# ):
#     try:
#         boxprint(sym,w,h)
#     except Exception as err:
#         print("an expection arrised" +str(err))
    
# #4. traceback - error debugging 

# def spam():
#     becon()
# def becon():
#     raise Exception("this is error message")
# spam

# import logging
# logging.basicConfig(level=logging.DEBUG, format =' %(asctime)s - %(levelname)s - %(message)s')
# logging.debug('start of program')

# def factorial(n):
#     logging.debug('start of factorial(%s)' %(n))
#     total=1
#     for i in range(1,n+1):
#         total*=i
#         logging.debug('i is'+ str(i)+', total is' +str(total))
#     logging.debug('end of factorial(%s)' %(n))
#     return total
# print(factorial(5))
# logging.debug('end of program')


# #modification
# import os
# import logging
# print("currect folder :",os.getcwd())
# logging.basicConfig(filename='myProgramlog.txt')
# logging.basicConfig(level=logging.DEBUG, format =' %(asctime)s - %(levelname)s - %(message)s')
# logging.debug('start of program')

# def factorial(n):
#     logging.debug('start of factorial(%s)' %(n))
#     total=1
#     for i in range(1,n+1):
#         total*=i
#         logging.debug('i is'+ str(i)+', total is' +str(total))
#     logging.debug('end of factorial(%s)' %(n))
#     return total
# print(factorial(5))
# logging.debug('end of program')
#how to dissable logging using dissable

# import random
# heads =0
# for i in range(1,1001):
#     if random.randint(0,1)== 1:
#         heads = heads+1
#     if i == 500:
#         print("halfway done")
#         breakpoint()
# print("heads came up" +str(heads) + 'times.')

#object oriented programming
# class - variables,methods/functions
#         blueprint or structure of a object
# student
#     data (attribute/variable)
#        name 
#        roll 
#        marks
#     behaviour(methods/ functions)
#        display_details()
#        calculate_grade()

# how can we define multiple attributes
# how do u define methods

# object- instance to access attribute 

# how would u invoke a class?

class smartlamp:
    brand='philips'
    power=12
lamp1=smartlamp()
print("lamp brand:" + lamp1.brand)
print("lamp power rating:", lamp1.power)

# types of constructors
#self is default parameter , 
