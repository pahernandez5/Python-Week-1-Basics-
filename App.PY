print ("This thing finally works") #prints output
print ("Priscilla Amarahi Hernandez") #prints output
# Variable = A container for a value (string, integer, float, boolean)
#            A variable behaves as if it was the value it contains
name = input("What is your first name?")
# this asksfor a string input/ a word/ string of characters 
# input 
print("My name is " + name )
# the plus means I am adding a variable into the sentence 
last_name = input("What is your last name?")
my_last_name = "your last name" # a string variable 
# a string variable is identified by "" quotations marks
# a string variable is surrounded by double quotation "" or single quotations ''
# whichever one you use you must be consistent
print("My first name is" + name + "My last name is" + last_name)
# number variables-- integers, floats
# integer - whole number 1,2,3,4,5
# float - decimal 3.1445
prompt = int(input("What is your age?"))
age = 21
# print("My age is " + str(age) )
print (f'My age is {age}') # f string
# type conversion is when we convert one type to another 
# boolean types
# true or false 
sunnyOutside = True  #/orFalse
classInSession = True  #/orFalse
prompt1 = input("Is class in session?")
prompt2 = input("Is it sunny outside?")
print(f'class is in session {classInSession}')
print(f'sunny outside {sunnyOutside}')
# float input 
prompt = input("What is the price of Bulls tickets?")
bullsTickets = 300.00
print(f'The price of Bulls tickets is {bullsTickets}')