# CS50 Interpreter Problem Set
# Prompt the user for one single expression
expression = input("Expression: ").strip()

# Split the expression into three parts separated by spaces
x, y, z = expression.split(" ")

# Convert x and z to numbers
num1 = float(x)
num2 = float(z)

# Perform the math and print formatted to 1 decimal place
if y == "+":
    print(f"{num1 + num2:.1f}")
elif y == "-":
    print(f"{num1 - num2:.1f}")
elif y == "*":
    print(f"{num1 * num2:.1f}")
elif y == "/":
    print(f"{num1 / num2:.1f}")


