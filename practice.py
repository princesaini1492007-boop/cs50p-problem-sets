import pandas as pd
import matplotlib.pyplot as plt
print("Successfully imported pandas and matplotlib.pyplot!")

def addition(a,b):
    return a + b

def subtraction(a,b):
    return a - b

def multiplication(a,b):
    return a * b        

def division(a,b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    else:
        return a / b    

x = float(input("Enter the first number: "))
y = float(input("Enter the second number: "))

print("Addition:", addition(x, y))
print("Subtraction:", subtraction(x, y))
print("Multiplication:", multiplication(x, y))
result_division = division(x, y)