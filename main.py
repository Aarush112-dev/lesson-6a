"""
Write a program to create function calculation() 
such that it can accept two variables 
and calculate addition and subtraction. 
Also, it must return both 
addition and subtraction in a single return call.
"""

def calculation(a,b):
    add = a+b
    subtract = a-b
    return add, subtract

print(calculation(5,7))

def sum(n):
    if n < 1:
        return n
    elif n == 1:
        return 1
    else:
        return n + sum(n-1)
    
print(sum(5))

def fibonnaci(n):
    if n <= 2:
        return 1
    else:
        return fibonnaci(n-1) + fibonnaci(n-2)
    
print(fibonnaci(3))