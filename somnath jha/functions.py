
# functions:-
# passing parameters and arguments.
def greet_user(name):
    print("hello,",name) # calling funtion with arggument
    greet_user("hero") 
    
#----> funtion arguments types
# positional arguments.
def add(a,b):
    print("sum is:",a+b)
    add(5,10)     
    
#  keyword argument.
def introduce(name, age):
 print(f"my name is {name}and im am{age}year old.")
introduce(age=29, name="hero")

# default arguments.
def greet(name='guest'):
 print("hello,",name)
greet()
greet("ram") 

# scope of variable.
# global variable
x = 100
# local variable
y = 50
print("inside function,x=",x)
print("inside function,y=",y)
function()
print("outside function,x=",x)
print(y)  