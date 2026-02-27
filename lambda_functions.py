#                   Lamda Functions
#👉 Synatx:
#       lambda arguments : expression
#👉      expression is a single statement not like java lambda multiple stamenets

square_func = lambda n : n*n # n*n is the return type

print(square_func(2))

#👉 Build-in Functions:
#👉  filter , map, sorted


numbers = {5,10,25,33,34,76,89}

odd_numbers = list(filter(lambda x : x%2 !=0,numbers))

print(odd_numbers)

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

list_bike_details = list(map(lambda x,y : x+"-"+y , bike_details.keys() , bike_details.values()))
print(list_bike_details)
