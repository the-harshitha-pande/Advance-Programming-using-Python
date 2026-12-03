import random
questions = [
    "What is Python?",
    "What are the features of Python?",
    "What is a variable?",
    "What is a data type?",
    "What is type casting?",
    "What is a Python module?",
    "What is a user-defined module?",
    "What is a Python package?",
    "What is a function?",
    "What is a user-defined function?",
    "What is inheritance?",
    "What is multiple inheritance?",
    "What is multilevel inheritance?",
    "What is polymorphism?",
    "What is encapsulation?",
    "What is abstraction?",
    "What is a class?",
    "What is an object?",
    "What is a constructor?",
    "What is __init__()?",
    "What is a list?",
    "What is a tuple?",
    "What is a set?",
    "What is a dictionary?",
]
question=random.choice(questions)
print("\n--Python Quiz--")
print("Question")
print(question)
answer=input("\n Enter your answer")
print("answer recorded successfully")
