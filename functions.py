#Functions Learning
#A function is a block of code which only runs when it is called.
#A function can return data as a result.
#A function helps avoiding code repetition.
#If No Return default it returns None

def greet_me():
    print("Hello Vignesh ! Welcome to Pyhton back")

greet_me()


def add_num(a,b):
    return a+b

print(add_num(10,25))
print(add_num(44,35))


#pass : Keyword to say I will implement code later
#pass does avoids syntax error but other error are thrown


def complex_logic():
    pass

print(complex_logic())

#Positional Arguments

def greet_user(name):
    print("Welcome !",name)

greet_user("Vignesh")

#Force Postional Arguments

def greet_user_1(name,/):
    print("Welcome !",name)

#greet_user_1(name="Vignesh") #Throws Error

greet_user_1("Vigneshwaran")

#Force Keyword Arguments
def welcome_user(*,name):
    print("Hello " ,name, " welcome to python learning!")

welcome_user(name ="Vigneshwaran !")

#Combining both
#👉 / can appear only once 
#👉 * can appear only once
#✅ POSITIONAL ARGUMENTS
    #👉 we can rename parameters later safely.
    #👉 Build in functions are position only
    #👉 Positional arguments are faster internally.


def calculator(value1,value2, / , *, operator):
    match operator:
        case "+":
            print("Addition :", value1+value2)
        case "-":
            print("Subtraction :", value1-value2)
        case "*":
            print("Multiplication :", value1*value2)
        case '/':
            print("Division :", value1/value2)

calculator(45,55,operator='+')
        
#PASSING TUPLES AS ARGUMENTS AND DICTICTINARY AS ARGUMENTS
#👉 *param_name --> Takes Tuple
#👉 **param_name --> Takes dictionary

def mini_sci_calc(*values,operator):
    holder=0
    match operator:
        case "+":
            for value in values:
                holder =holder+value
            print("Addition result:", holder)
        case "-":
            for value in values:
                holder =holder-value
            print("Subtraction result:", holder)
        case "*":
            for value in values:
                holder =holder*value
            print("Multiplication result:", holder)
        case '/':
            for value in values:
                holder =holder/value
            print("Division result:", holder)

mini_sci_calc(25,25,25,25,100,operator="+") #Last Key-word Parameter is mandatory to make this clear

#👉 Positional arguments always comes before keyword arguments.
#👉 Because Python fills parameters left-to-right. After a keyword is used, positional values become ambiguous, so they are not allowed.

def mini_sci_calc1(operator,*values):
    holder=0
    match operator:
        case "+":
            for value in values:
                holder =holder+value
            print("Addition result:", holder)
        case "-":
            for value in values:
                holder =holder-value
            print("Subtraction result:", holder)
        case "*":
            for value in values:
                holder =holder*value
            print("Multiplication result:", holder)
        case '/':
            for value in values:
                holder =holder/value
            print("Division result:", holder)

mini_sci_calc1("+",25,25,25,25,100)


def bike_diplayer(**values):
    for(company,bike) in values.items():
        print(company,bike,sep="-")


    
bike_diplayer(RE="CLASSIC 350",Enfield="INTERCEPTOR")

print("*****************")
def car_diplayer(car_type,**values):
    print("Car Type :", car_type)
    for(company,bike) in values.items():
        print(company,bike,sep="-")

car_diplayer("NEW",RE="CLASSIC 350",Enfield="INTERCEPTOR")

print("*****************")


#👉 UNPACKING THE ARGUMENTS

def bike_models(bike1,bike2,bike3):
    print(bike1,bike2,bike3,sep="-")

bikes = ["Classic 350", "Bullet","Himalayas"]

bike_models(*bikes)

print("*****************")

def my_function(fname, lname):
  print("Hello", fname, lname)

person = {"fname": "Emil", "lname": "Refsnes"}
my_function(**person) # Same as: my_function(fname="Emil", lname="Refsnes")





