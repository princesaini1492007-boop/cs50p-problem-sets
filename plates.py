# Cs50 Vanity Plates Problem 
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # 1. Length must be between 2 and 6 characters
    if not (2 <= len(s) <= 6):
        return False

    # 2. Must start with at least two letters
    if not s[:2].isalpha():
        return False

    # 3. No periods, spaces, or punctuation marks allowed
    if not s.isalnum():
        return False

    # 4. Numbers cannot be in the middle, and the first number cannot be '0'
    for i, char in enumerate(s):
        if char.isdigit():
            # If the first digit is '0', or the rest of the string isn't all digits
            if char == "0" or not s[i:].isdigit():
                return False
            # Once the first digit is validated, no need to check further
            break

    return True


if __name__ == "__main__":
    main()

