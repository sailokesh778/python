"""#example int data type
val1 = int(input("enter val1:"))
val2 = int(input("enter val2:"))
print("val1+val2=", val1 + val2)  #addition
print("-val1-val2=", val1 - val2)  #subraction
print("val1*val2=", val1 * val2)  #multiplication
print("val1 / val2=",val1/val2)      #division
"""
#example for string data type
#concatenation of two settiongs
first_name = input("enter first name:")
last_name = input("enter last name:")
print("full name:", first_name + " " + last_name)
#string repetition
print("repeated name:", first_name * 3)
#string slicing
print("slice name(first 3 char:", first_name[: 3])
#string length
print("length is", len(first_name))
#string conversion
print("upper case:", first_name.upper())
print("lower case:", first_name.lower())
#swap case
print("string swap case: ", last_name.swapcase())



