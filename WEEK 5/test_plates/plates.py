def main():
    plate = input("Plate: ")

    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    if len(s)==1:
        return False

    if len(s) <= 6 and s.isalpha():
        return True

    if len(s) < 2 or len(s) > 6:
        return False

    if not s[0:2].isalpha():
        return False

    digit_position = None

    for n, char in enumerate(s):
        if char.isdigit():
            digit_position = n
            break

    if s[digit_position] == '0':
        return False

    if digit_position is not None and not s[digit_position:].isdigit():
        return False
    return True

if __name__ == "__main__":
    main()
