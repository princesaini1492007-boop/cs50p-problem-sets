#Cs 50 Grocey problem set
# Cs 50 Grocery problem set
def main():
    grocery = {}

    while True:
        try:
            item = input().strip().upper()
            if item:
                grocery[item] = grocery.get(item, 0) + 1
        except EOFError:
            print()
            break

    for item in sorted(grocery):
        print(f"{grocery[item]} {item}")


if __name__ == "__main__":
    main()


