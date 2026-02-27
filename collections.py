import random
list_obj =[]

print(type(list_obj))


list1 =[1,3, "vignesh",False,3.5]

print(list1)

print("******** DONE ******")

names =["vignesh" ,"karupusamy" ,"Suresh","kalaivani"]

my_fav_names = [n for n in names if n ==("vignesh") or n == "Suresh"]

print (my_fav_names)

print("******** DONE ******")

print(names[1])
print("Negative value Item : " ,names[-1]) # Negative will pick up the last item.

print("******** DONE ******")
print("******** Range of Items ******")

print("Range of Items :" ,names[1:3])
print("Range of Items 2:" ,names[:3])

print("******** DONE ******")
print("******** Check if Itwm exist ******")

print("Check if Item exist:", end =" " )
if "kamban" in names :
    print ("Exist")
else:
    print ("Not-Exist")

print("******** DONE ******")
for name in names:
    print(name)
print("******** DONE ******")
for name in names:
    if name == "karupusamy":
        continue;
    else:
        print(name)
print("******** DONE ******")
print("******** DELETING AN ITEM ******")
del names[3]
for name in names:
    print(name)
print("******** DONE ******")
print("******** Picking random item from the list *********")
print(random.choice(names))

print("******** DONE ******")
print("************ Accessing the Items in the List ************")

fruits = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]

print(fruits[1])
print("Items : ",fruits[1:3])
print("Items : ",fruits[:3])
print("Items : ",fruits[3:])
print("Items with Negate: ",fruits[-3:])


print("******** DONE ******")
print("************ Change the Items in the List ************")

fruits[1] = "Tree"  #Replace the 1st index
print(fruits)

fruits[1:3]=["Branches","leaves"] #Replace the 1st & 2nd index but leaves 3rd
print(fruits)

fruits[3:4]=["stem"] #Replace the 3rd index but leaves 4th
print(fruits)

fruits[1:]=["roots"] #Replaces all other 
print(fruits)
fruits[1:]= ["banana", "cherry", "orange", "kiwi", "mango"]
print(fruits) #Replaces all other from 1st index

fruits[:1]=["roots"] #Replaces only one at 0th index as 1st index is left
print(fruits)

fruits[:0]=["stem"] #NOT REPLACE BUT INSERT before 0th index as 0th index is left
print(fruits)


print("Insert an item into list without replacing it ")

fruits.insert(0,"Ram Seetha")

print(fruits)
print("******** DONE ******")

print("******** INSERTING ITEM INTO ITEM ******")
#In Python, this is a tuple - an immutable, ordered collection of items.

fruits=["Apple","BANANA","RAM SEETHA"]
theTuple =("Water Apple","supporta")

fruits.append("Kiwi")
fruits.insert(0,"Mango")
print(fruits)

fruits.extend(theTuple)
print("Afert Extending :" , fruits , sep=" - ")

print("******** DONE ******")
print("******** REMOVING SPECIFIC ITEM FROM ITEM ******")

fruits.remove("Mango")
print(fruits)
fruits.pop()
print(fruits)
fruits.pop(0)
print(fruits)
del fruits[0]
print(fruits)
fruits.clear()
print("Completly Clear : " , fruits)

print("******** DONE ******")
print("******** Loop through the index Numbers ******")


thisList = ["apple", "banana", "cherry"]
for i in range(3):
    print(thisList[i])


print("******** DONE ******")
print("******** List Comprehension ******")

#newlist = [expression for item in iterable if condition == True]



fruits = [fruit for fruit in ["apple", "water apple", "banana","cherry","apple cherry"] if "apple" in fruit]

print(fruits)

newlist = [x for x in range(100) if x % 5 ==0]
print(newlist)

new_list = [x for x in range(5)]
print(new_list)

fruits=["apple", "water apple", "banana","cherry","apple cherry"]

uppercase_fruits = [x.upper() for x in fruits]

print(uppercase_fruits)

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
new_list = ['ramya' if x=='banana' or x =='apple' else 'orange' for x in fruits]

print("******** DONE ******")
print("******** List SORTING ******")

fruits = [ "banana","apple", "kiwi","cherry",  "mango"]
print("Without Sorting :" , fruits)
fruits.sort()
print("With    Sorting :",fruits)
fruits.sort(reverse=True)
print("With rev Sorting :",fruits)
fruits = [ "banana","apple", "kiwi","cherry",  "mango"]
print("Without Flipping          :" , fruits)
fruits.reverse()
print("Flip the list upside down :",fruits)

#sort(key=myfunc) sorts elements based on the value returned by myfunc, not the actual number itself.

fruits=["apple", "water apple", "banana","cherry","apple cherry"]

def sortFunction(n):
    if "apple" in n:
        return n.upper() # Here upper case value will not printed but based on the this value the o/p is sorted.
    return n

fruits.sort(key = sortFunction)

print("Sorted Fruits :" , fruits)

fruit = "apple"

fruits=list(fruit)
fruits1= fruits.copy() # new List Object
print(fruits , fruits1)


fruits1.extend("hello")
print(fruits1)
fruits1.extend(["hello"])
print(fruits1)

print("******** DONE ******")
print("******** List METHODS ******")

fruits=["apple", "water apple", "banana","cherry","apple cherry"]


print(fruits.count("apple"))
print("Index :" ,fruits.index("cherry"))
print("Length :",len(fruits))

















