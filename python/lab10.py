def outer():
    message = "Hello mca students"
    def inner():
        print (message)
    return inner
greet = outer()
greet()
print("inspect closure:\n", greet)#greet is closure object
print("\ninspect using __closure__\n",greet.__closure__)
print("\ncell content",greet.__closure__[0].cell_contents)

#why use nested functions?
def process_marks(marks):
    def is_valid(mark):
        return 0<= mark <= 100
    for mark in marks:
        if is_valid(mark):
            print(mark)
process_marks([84,68,32,57,0])

#lexical scope means that scope of a variable is determined by where the code is written not by where we call it 

#LEGB- local,enclosing,global,builtin
#non local

college="amrita university"#global scope
def create_result(student_name):#student_name is free variable
    course = "MCA" #enclosing scope
    def display_result(marks):#marks is local parameter
        result = "pass" if marks >=40 else "fail"
        print("student :", student_name)
        print("course:",course)#print()
        print("college:",college)#not local or enclosing
        print("result:",result)#result is local scope
    return display_result   
python_version="Python 3.13" #global scope
result=create_result("Shantha")#closure object
result(85)


#student marks grade calculator
def create_grade_calculator(pass_marks):
    def calculate(marks):
        if marks >= pass_marks:
            return "pass"
        else:
            return "fail"
    return calculate
#result_checker = create_grade_calculator(48)
ug_grade_checker=create_grade_calculator(50)
pg_grade_checker=create_grade_calculator(40)

print("Result:",ug_grade_checker(50))
print("Result:",pg_grade_checker(40))

#non local
def create_account(initial_balance):
    balance=initial_balance
    def deposit(amount):
        nonlocal balance
        balance=balance+amount
        return balance
    return deposit
account=create_account(5000)
print(account(2000))
print(account(5000))