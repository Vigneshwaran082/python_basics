#Collection : Set in Python
#A set is a collection which is unordered, unchangeable*, and unindexed.
#Duplicates are not allowed
#Unchangeable : You cannot replace a item in set once created.
#True and 1 is considered same 
#False and 0 is considered the same value:

myset = {"apple","banana","cherry","banana",True,1,False,0} 

print(myset)
#myset[0]=("kiwi")
#print(myset)

new_set = set(("RE" , "Honda","Hero")) #Note 2 brackets used

print(new_set)

print( "RE" in new_set)

print( "RE" not in new_set)

new_set.update(["Apache"])


print(new_set)


new_set.add("Interceptor")

print(new_set)


new_list =list(new_set)

print("Removed Item :", new_list.remove("Interceptor"))
print(new_list)

try:
    new_list.remove("Interceptor")
except Exception as e:
    print ("List throw an error ")

new_set = set(new_list)
new_set.discard("Interceptor") # No error thrown 


new_set.pop()
print(new_set)

print("New Set before clearning :", new_set)
new_set.clear()
print("New set after clearning :" , new_set)
new_list.clear()
print("New list after clearning :" , new_list)
mytuple = ("apple","banana","cherry","banana",True,1,False,0)
#In Tuple you cannot change any value so clear method is not available
#print("My Tuple before clearning" ,mytuple)
#mytuple.clear()
#print("My tuple after clearning",mytuple)

#Un-Ordered Set
new_set = set(("RE" , "Honda","Hero")) 

for bike in new_set:
    print(bike); #Here bike names not always ordered , it will be displayed in any order


print("********** DONE ***********")
#SET METHODS TO JOIN : UNION()
#RETURNS NEW SET

list_bike = ["RE","HERO","HONDA"]
list_bike_2 = ["TVS","DAVID_HARDLY","BAJAJ"]
set_car ={"AMAZE","ALTROZ","THAR"}
set_car_2 ={"HONDA_CITY","PUNCH","SCORPIO"}
tuple_vehicle=("Lorry","Auto","Tembo")

set_car_3 = set_car.union(set_car_2) # Union Takes any iterable object

print(set_car_3)
#Tuple has no union object
#set_vehicle_2 = tuple_vehicle.union(set_car_2)
#List has no union method but has extend method
list_bike_3=list_bike.extend(list_bike_2)
print("List_Bike :",list_bike_3)

#LIST AND SET
set_car_4 = set_car.union(list_bike).union(list_bike)
print("SET & LIST -CAR & BIKE UNION MULTIPLE: " , set_car_4)
#TYPE 2
set_car_4 = set_car.union(set_car_2,list_bike)
print("SET CAR & BIKE : " , set_car_4)


set_car_5 = set_car | set_car_2   # Only works with SET not with List
print("SET -CAR UNION : " , set_car_5)

set_car_6 = set_car | set_car_2 |set_car_3  # Only works with SET not with List
print("SET -CAR Multiple UNION : " , set_car_6)

print("********** DONE ***********")
# SET METHOD : UPDATE()
#RETURNS ORIGINAL SET

list_bike = ["RE","HERO","HONDA"]
list_bike_2 = ["TVS","DAVID_HARDLY","BAJAJ"]
set_car ={"AMAZE","ALTROZ","THAR"}
set_car_2 ={"HONDA_CITY","PUNCH","SCORPIO"}
tuple_vehicle=("Lorry","Auto","Tembo")

set_car.update(set_car_2)
print(set_car) #Here samy obj is updated

set_car ={"AMAZE","ALTROZ","THAR", "THAR"} #Reverting

set_car.update(list_bike)

print(set_car)

#intersection()

set_car ={"AMAZE","ALTROZ","THAR"} #Reverting
set_car_2 ={"HONDA_CITY","PUNCH","SCORPIO","AMAZE"}

set_car_3= set_car.intersection(set_car_2)

print(set_car_3)

set_car_3 = set_car & set_car_2 # Second way of doing this 
print(set_car_3)

#intersection_update()

set_car.intersection_update(set_car_2)
print(set_car)

set_item = {True,False}
set_item_2= {1,0}

set_item.intersection_update(set_item_2)
print(set_item)

#difference [or] - : to get only the difference

set_car ={"AMAZE","ALTROZ","THAR"} #Reverting
set_car_2 ={"HONDA_CITY","PUNCH","SCORPIO","AMAZE"}

set_car_3 = set_car.difference(set_car_2)

print(set_car_3)

#Method 2
set_car_3 = set_car - set_car_2

print(set_car_3)

#Symmetric_differences() 0R ^

set_car ={"AMAZE","ALTROZ","THAR"} #Reverting
set_car_2 ={"HONDA_CITY","PUNCH","SCORPIO","AMAZE"}

set_car_3 = set_car.symmetric_difference(set_car_2)
print(set_car_3)

list_bike = ["RE","HERO","HONDA"]
list_bike_2 = ["TVS","DAVID_HARDLY","BAJAJ"]
set_car ={"AMAZE","ALTROZ","THAR"} #Reverting
set_car_2 ={"HONDA_CITY","PUNCH","SCORPIO","AMAZE"}

set_car_3 = set_car | set_car_2

print(set_car_3)


list_1 = [True,1]
set_1 ={True,1}
tuple_1 = (True,1)

print(list_1)
print(set_1)
print(tuple_1)



















