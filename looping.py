from random import randint

print("************** Looping************")


#print(randint(1000,9999))


s ="aabbmccddffgehhuuI"

# First non-repeating character
character = None
count = 0
stringLengthCount= len(s)
while count !=stringLengthCount :
    numberOfOccurences =0
    character = s[count]
    for x in s:
        if(x == character):
            numberOfOccurences += 1;
        if(numberOfOccurences == 2):
            break
    if(numberOfOccurences ==1):
        print(" First non-repeating character is :" , character)
        break;
    count=count+1;
print("Done")

    
# ALL Non-repeating characters
character = None
count = 0
stringLengthCount= len(s)
while count !=stringLengthCount :
    numberOfOccurences =0
    character = s[count]
    for x in s:
        if(x == character):
            numberOfOccurences += 1;
        if(numberOfOccurences == 2):
            break
    if(numberOfOccurences ==1):
        print(" Non-repeating character is :" , character)
    count=count+1;
print("Done")

# Reverse Words only
#input = "Python is very powerful"
#output = "powerful very is Python"
#Do not use split() .

input = "The python language is very powerful"
output = ""
string_length =len(input)
last_empty_String=string_length
while string_length !=-1:
    if(input[string_length-1] ==" ") or (string_length== 0):
        output=output+input[string_length:last_empty_String]
        if(last_empty_String == len(input)): # To Make sure to append empty string for last word
            output =output+" "
        last_empty_String=string_length
    string_length =string_length-1
       
    
print("Reversed String :",output)
    

# Reverse Words only
#input = "Python is very powerful"
#output = "powerful very is Python"
#Do not use split() or slicing.

input = "A python language is very powerful"
output = ""
string_length =len(input)
last_empty_String=string_length
while string_length !=-1:
    if(input[string_length-1] ==" ") or (string_length== 0):
        current_pointer =string_length
        while current_pointer != last_empty_String :
            output = output + input[current_pointer]
            current_pointer+=1
        if(last_empty_String == len(input)): # To Make sure to append empty string for last word
                output =output+" "
        last_empty_String = string_length 
    string_length -=1
       
    
print("Reversed String without slicing :",output)

print("*** Done ***")

#Group by first letter:
#I/P : data = ["apple", "ant", "bat", "ball", "cat"]
#O/P : {  'a': ['apple','ant'],  'b': ['bat','ball'],  'c': ['cat'] }

data = ["apple", "ant", "bat", "ball", "cat"]

dic ={}

for item in data:

    firstCharacter = item[0]
    listOfItem = dic.get(firstCharacter)
    if listOfItem is None:
        listOfItem = [item]
    else:
        listOfItem.append(item)
    dic[firstCharacter] = listOfItem

print(dic)
        
print("*** Done ***")


#Fibonacci Series
#input 5
#output 0,1,1,2,3,5,8

input = 14

entryPoint =0
nextPoint =1
while entryPoint < input:
        print(entryPoint, end =" ")
        if(nextPoint < input):
            print(nextPoint, end =" ")
        entryPoint = entryPoint + nextPoint
        nextPoint = entryPoint + nextPoint
        
print()
print (1,3,False, "Vignesh",4.5, sep = "-")










