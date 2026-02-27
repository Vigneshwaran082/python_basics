#           CLASS & OBJECT IN PYTHON
#👉

#Class construction
class SampleClass:
    pass

class Fruit:
    colour = "RED";

fruit_obj = Fruit()
print(fruit_obj.colour)

del fruit_obj


#👉 Construtor
#👉    All classes have a built-in method called __init__(),
#      which is always executed when the class is being initiated.

class Person:

    def __init__(self,name,age):
        self.name =name
        self.age=age

    def greet_person(self):
        print("Hello ,",self.name,"!")


p1=Person("Vignesh" ,36)
p1.greet_person()


#👉 Default values to constructor

class Fruit:
    #Class property
    species ="DOMESTIC"
    
    def __init__(this, /, name,*,color='RED' ):  #NOTE , POSITIONAL ARGUMENTS & KEYWORD ARGUMENTS ARE FORCED HERE BUT ITS NOT NEEDED
        this.color = color  #Instance property
        this.name =name

    def show_details(self):
        print(self.name , "fruit is ", self.color , " in color!")

    def __str__(self):
        return f"Color: {self.color} , name: {self.name}"

apple = Fruit("apple")
supporta = Fruit("SUPPORTA",color="brown")

apple.show_details()
supporta.show_details()
print(apple.species )

#👉 Class Properties and Methods
print(Fruit.species, " " ,Fruit.show_details(apple) )
print("*************")

#👉 Deleting a properties in Python
f1 = Fruit("banana")
del f1.color
try:
    print(f1.color)
except Exception:
    print("Error")


#Modifying class Properties
Fruit.species ="Wild"

print("Modified Property :", Fruit.species)

print(apple)




class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def celebrate_birthday(self):
    self.age += 1
    print(f"Happy birthday! You are now {self.age}")

p1 = Person("Linus", 25)
p1.celebrate_birthday()
p1.celebrate_birthday()

