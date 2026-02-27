print("Decision Making :")
"""
#check if number is even or odd

try:
    number = int(input("Enter a number"));

    if number%2 ==0 :
        print("Given Number is Even Number");
    else:
        print("Given Number is Odd number");
except Exception as X:
    print("Please give number and try again")

print(" Check If Person is eligible for vote ")

try:
    age = int(input("Enter you age "))
    if age >=18:
        print("You are eligible for vote")
    else:
        print("You are not elogible to vote ")
except ValueError as e:
    print ("Please enter number and try again")



print(" Find the greater of two numbers. ")

try:
    number1= int(input("Enter a number 1 :"));
    number2= int(input("Enter a number 2 :"));

    if number1 > number2 :
        print("Number one is greater ")
    else:
        print("Number two is greater ")

except ValueError as v:
    print ("Please enter number for both values and try again")



print("*********** Find the a year Is Leap Year or not ***************")

#LOGICS:
    #Year is divisible by 4
    #Year is not divisible by 100
        # OR
    #Year is divisible by 400

try:
    year = int(input("Enter the year :"))
    
    if((year%4 ==0) and (year % 100 !=0 )) or ((year%400 ==0)):
        print("Given year is a leap year ")
    else:
        print("Given year is not a leap year ")
    
except ValueError as er:
    print ("Please enter number for year and try again")



print("*********** Check If number is vowel or consanent ***************")

character = input("Enter the character :")
if (character[0] == 'A' or character[0] == 'a') or (character[0] == 'E' or character[0] == 'e') or (character[0] == 'I' or character[0] == 'i') or (character[0] == 'O' or character[0] == 'o') or (character[0] == 'U' or character[0] == 'u') :
     print("Given character is Vowel")
else:
     print("Given character is not a vowel")



print("***********  Largest of 3 numbers  ***************")


try:
    number1= int(input("Enter a number 1 :"));
    number2= int(input("Enter a number 2 :"));
    number3= int(input("Enter a number 3 :"));

    if number1 == number2 == number3:
        print("All are equal ")
    elif number1 > number2 and number1 > number3:
        print("Number one is greater ")
    elif number1 == number2 and number2 > number3:
        print("Number one & number two is greater ")
    elif number2 > number3 :
        print("Number two is greater ")
    elif number2 == number3 and number3 > number1 :
        print(" Number 2 and number 3 are equal")
    else:
        print("Number three is greater ")

except ValueError as v:
    print ("Please enter number for both values and try again")

"""








    




