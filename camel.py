cd pset2
# CS50 Camel Problem Set
camel = input("camelCase: ")
snake = ""

for letter in camel:
    if letter.isupper():
        snake += "_" + letter.lower()
    else:
        snake += letter

print("snake_case:", snake)
