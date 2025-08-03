def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):

    if s[0:1].isalpha() == False:
        return False
    if len(s) > 6 or len(s) < 2:
        return False

    i = 0
    while i < len(s):
        if s[i].isalpha() == False:
            if s[i] == '0':
                return False
            else:
                break
        i += 1

    for c in s:
        if c in ['.',' ','!','?']:
            return False

    return True

if __name__ == "__main()__":
    main()
