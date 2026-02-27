#               GENERATORS
#👉 return returns the values and exist the method. While yield return the value and continue the method
#A generator does NOT run when you create it.
#It runs only when:
#👉    next(gen)
#👉    OR for x in gen
#👉    OR send()
#
#Creating it just returns a generator object, not execution.

def print_bike_names():
    yield "Royal Enfield"
    yield "TVS"
    yield "Hero Honda"


for bike in print_bike_names():
    print(bike)


print("************")
gen =print_bike_names()
print(next(gen))
print(next(gen))
print(next(gen))

try:
    print(next(gen)) # This will raise StopIteration
except Exception:
    print("Raised Stop iteration Exception")
