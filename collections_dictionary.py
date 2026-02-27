#dictionaries in python

#Creation
my_bike_dict = {"RE":"Classic 350",
           "HERO_HONDA":"CD 100",
           "TVS":"APACHE",
           "YAMAHA":"CRUX"}

print("Bike Dictionary :",my_bike_dict)

my_bike_dict_1 = dict({"RE":"Thunderbird"})

print("Bike dictionary :" , my_bike_dict_1)

print("No of Bikes in my Stock Pill :" , len(my_bike_dict))
print()
print("Data-Type :" , type(my_bike_dict))

#Accesing the Item:

print("My RE MOdel is :" , my_bike_dict["RE"])
print("My TVS MOdel is :" , my_bike_dict.get("TVS"))
#REMOVE THE ITEMS
print("My HONDA Model is :" , my_bike_dict.pop("HERO_HONDA"))
print("My HONDA Model is :" , my_bike_dict.popitem())
print("Current Items :",my_bike_dict)

#Access:
my_bike_dict = {"RE":"Classic 350",
           "HERO_HONDA":"CD 100",
           "TVS":"APACHE",
           "YAMAHA":"CRUX"}

for company in my_bike_dict.keys():
    print(company ,end =" ,")
print("\n---------")
for model in my_bike_dict.values():
    print(model ,end =" ,")
print("\n---------")
for company,model in my_bike_dict.items(): #Returns items in the form of Tuple
    print(company ,model, sep =" : ",end =" ,")
    print(type(company),type(model))
    
if "RE" in my_bike_dict.keys():
    print("RE Exist in my bike model")
else:
    print("RE Not Exist in my bike model")


print("------^^ CHANGING/UPDATING DICT ^^------")

my_bike_dict = {"RE":"Classic 350",
           "HERO_HONDA":"CD 100",
           "TVS":"APACHE",
           "YAMAHA":"CRUX"}

my_bike_dict["RE"] ="Thunderbird"
my_bike_dict.update({"BAJAJ":"PULSOR" , "ATHER":"450X"})
print(my_bike_dict)

print("------^^ LOOPING IN DICT ^^------")
for company in my_bike_dict: # This is equal to my_bike_dict.keys
    print(company)

print("------^^ METHODS IN DICT ^^------")
keys =("THINKPAD","TRAVELMATE","INSPIRION")
value = "LAPTOP"

laptop_models = dict.fromkeys(keys,value)

print(laptop_models)

list1 = [1,2,3]

list1[-7:-5]=[4,5]

print(list1.append(1))
print(list1)

set ={1,2,3}
set.add(4)

print(set)

list1.extend([9,12,13])

list1.remove(13)
print(list1)
list1.clear()
print(list1)

l = [1, 2, 2, 3]
l.remove(2)
print(l)

testTuple =(1,2,3)
del testTuple

list3 = [2, 3, 5]
list4 = [1, 2, 3]

list5 = list4 & list3
print(list5)




