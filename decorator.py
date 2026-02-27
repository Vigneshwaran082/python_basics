#Decorator in Python / FOR ME: Annotation in python
#👉 Decorators let you add extra behavior to a function, without changing the function's code.

"""
def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

def say_hello():
    print("Hello!")

# The manual decoration process:
say_hello = my_decorator(say_hello)
say_hello()

#👉 The @ Sugar
#👉 Instead of the manual assignment above, Python uses the @ symbol as "syntactic sugar" to make it cleaner:

@my_decorator
def say_hello():
    print("Hello!")

#👉3. Handling Arguments: *args and **kwargs
#If the function you are decorating takes arguments (like add(a, b)), your wrapper inside the decorator must be able to accept them. We use *args and **kwargs to ensure the decorator is universal.
def debug(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@debug
def add_numbers(x, y):
    return x + y

add_numbers(5, 10)

"""

def change_case(funct):
    def function_to_return():
        string = funct()
        if "," in string:
            index_of_comma =string.index(",")
            name = string[index_of_comma:]
            welcome = string[:index_of_comma]
            return welcome + name.upper()
        else:
            return funct()
    return function_to_return
@change_case
def user_info():
    return "Hello , Vignesh"


print(user_info())


bike_details = {
    "Royal Enfield": "Classic 350",
    "TVS": "Apache RTR 160",
    "Bajaj": "Pulsar NS200",
    "Yamaha": "R15 V4",
    "Honda": "Hornet 2.0",
    "KTM": "Duke 200",
    "Suzuki": "Gixxer SF",
    "Hero": "Xtreme 160R",
    "Kawasaki": "Ninja 300",
    "Jawa": "42"
}


def append_company_details(funct_to_called):
    print("Decorator Called")
    def wrapper(bike_name):
        return bike_name +"-"+ bike_details[bike_name]
    return wrapper
    
@append_company_details
def print_bike_details(bike_name):
    return "Classic 350"

print(print_bike_details("Royal Enfield"))

#👉 outer(arg)          ← decorator setting
#👉     middle(func)    ← receives function
#👉         wrapper()   ← called later

#args → func → wrapper
#(Python)(Python)(You)

print("*************************")

def append_bike_details(company_name):
    def append_bike_details(funct_to_called):
        print("Decorator Called")
        def wrapper(bike_name):
            return company_name +"-"+ bike_name
        return wrapper
    return append_bike_details
    
    
@append_bike_details("Classic 350")
def print_bike_details(bike_name):
    return bike_name

print(print_bike_details("Royal Enfield"))



#When append_bike_details encountered
#print_bike_details =append_bike_details(print_bike_details)



def deco(func):
    def wrapper(n):
        func(n)
    return wrapper

@deco
def actual_function(n):
    print(n)

actual_function("5")

print("*************************")

def counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

c1 = counter()
c2 = counter()

print(c1())  # 1
print(c1())  # 2
print(c2())  # 1





