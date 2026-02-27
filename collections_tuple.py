#Tuple items are ordered, unchangeable, and allow duplicate values.

tuple1 = ()

print(tuple1)
print(len(tuple1))

fruitTuple = ("mango","apple" ,"banana", "banana")
print("Tuple :",fruitTuple)

fruit_list = ["Water apple"]


fruit_list.extend(fruitTuple)

print(fruit_list)
print(fruit_list[0])
print(fruitTuple[0])
print(len(fruitTuple))


one_item_tuple= ("Royal ENfield" ,)
print(type(one_item_tuple))


actual_string = ("Hero Honda")
print(type(actual_string))


another_way_to_create_tuple = tuple("UniCorn")

print(type(another_way_to_create_tuple))

fruit_list = ["mango","apple" ,"banana", "banana","water apple"]

print(fruit_list[1:3])


new_tuple = (1,"vignesh",2,"suresh")

print(new_tuple)
print(new_tuple[1])
print(new_tuple[-1])

#Creating a tuple changing into List, add a item and then back to tupple


fruit_tuple_1 = ("mango","apple" ,"banana")

try:
    fruit_tuple_1[0]="Water Apple"
except Exception as e:
    print("Tupple access exception occured")

fruit_list_1 = list(fruit_tuple_1)
fruit_list_1.append("water apple")

fruit_tuple_2 =tuple(fruit_list_1)
print(fruit_tuple_2)


#Adding tuple to tuple is possible

fruit_tuple_1 += fruit_tuple_2

print(type(fruit_tuple_1))
print(fruit_tuple_1)


print("****** DONE *****")
print("Unpacking a Tuple")

bikes = ("RE", "Hero","Honda","TVS")

bullet,bike,cd100,scooter =bikes

print(bullet)
print(bike)
print(cd100)
print(scooter)

(bullet, *bike)=bikes

print(bullet)
print(bike)



(bullet, *bike,moped)=bikes

print(bullet)
print(bike)
print(moped)

print("**** DONE ****")
print("*** Multiply Tuples ***")


tuple_item = (1,2,3)
new_tuple_item = tuple_item * 2
print(new_tuple_item)













