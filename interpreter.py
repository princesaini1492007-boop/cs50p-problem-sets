# CS50 Interpreter Problem Set 
x = int(input("Enter a number: "))
y = input("Enter an operation (+, -, *, /): ")
z = int(input("Enter another number: "))

if y == "+":
    print(x+z)
elif y == "-":
    print(x-z)
elif y == "*":
    print(x*z)
else:
    if y == "/":
        if  z ==0:
            print("Error: Division by zero is not allowed.")
        else:
            print(x/z)

            