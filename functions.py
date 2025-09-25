#functions
#A function is a block of reusable code that performs a specific task
#symtax:
def formation_name():
    #code block 
    print("hello,world!")

    #example:
    def great():
    print("welcome to python funtions!")
great()


#passing parameters and arguments:
#example:
def greet_user(name):
    print("Hello, ",name)
#calling the function with an argument
greet_user("loki")

#function Arguments types;
#1. positional arguments
#Example:
def add(a, b):
    print("sum is:", a+b)
    add(5,10)