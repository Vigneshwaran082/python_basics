#               RECURSION
#👉

#Fibonacci Sequence
#0,1,1,2,3,5,8,13

def fibonacci_sequence(n):
    if(n <=1):
        return n
    else:
        return fibonacci_sequence(n-1) + fibonacci_sequence(n-2)
        

print(fibonacci_sequence(5))
    
