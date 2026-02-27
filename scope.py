#SCOPES IN PYTHON
#👉 LOCAL-SCOPE
#👉 OUTER-SCOPE
#👉 GLOBAL-SCOPE

#👉 Global Scope
name ="Vignesh"

def greet_user():
    print("Hello ", name)

greet_user()

print("****** LOCAL AND OUTER SCOPE ****")


def user_info():
    name = "vignesh"
    mobile = 987643210
    age =35
    def address_info(): #Cannot be called outside User_info
        address ="Erode,TamilNadu"
        def pincode_info(): #Cannot be called outside address_info
            pincode1=638101
            global pincode
            pincode =638101 ## Accessing anywhere
            print("Hello ," , name ,"!")
            print("mobile :" , mobile )
            print("Age :" , age )
            print("Address : ",address)
        try:
            print("Pincode :" , pincode1) # Will not have Access
        except BaseException as e:
            print("ERROR:: Pincode Declared inside another function ")
        pincode_info()
    address_info()    

user_info()
print("Pincode ,", pincode)


print("****** RETURN INNER FUNCTION ****")

def outer():
    def inner():
        print("Hello From Inner Function")
    return inner # Inner function returned

inner_function = outer()
inner_function()









