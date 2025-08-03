while True:
    try:
        fraction = input("Fraction:")
        v1, v2 = fraction.split("/")
        v1 = int(v1)
        v2 = int(v2)

        if v1 > v2 or v1 < 0 or v2 <= 0:
            raise ValueError

        result = round((v1 * 100) / v2)
        if result <= 1 :
            print("E")
            break
        elif result >= 99:
            print("F")
            break
        else:
            print(f"{result}%")
            break
    except (ValueError, ZeroDivisionError):
        pass
