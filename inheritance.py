#👉                  Inheritance

class Human:
    def walk(self):
        print("I am walking")


class Person:

    def __init__(self,name,age):
        self.name =name
        self.age=age

    def greet_person(self):
        print("Hello ,",self.name,"!")
        print(f"Good to know you are just {self.age} !.")

    def __str__(self):
        return f"Person :: {self.name} : {self.age}"


        

class Student(Person, Human):
    def __init__(self,name,age,school,std):
        #Person.__init__(self,name,age)
        super().__init__(name,age) #This is the Best practice and you should not pass self here
        self.school =school
        self.std =std

    def __str__(self):
        return f"Student :: {self.name} : {self.age} : {self.school} :  {self.std}"
        
s1= Student("Vignesh",36,"navarasam","1")

s1.greet_person()
s1.walk()

print(s1)

#👉 OVERRIDNG

class CAR:
    
    def __init__(self,name,year_of_mfg):
        self.name =name
        self.year_of_mfg=year_of_mfg

    def move(self):
        print("I am moving :")

class Maruti(CAR):

    def __init__(self,name,year_of_mfg,model,varient):
        super().__init__(name,year_of_mfg)
        self.model =model
        self.varient =varient

    def move(self):
        print("I am moving soomthly")


m1 = Maruti("Maruti car" ,2015,"Alto 800", "TOP")

m1.move()

















