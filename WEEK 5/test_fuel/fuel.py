def main():
    while True:
        try:
            fraction = input("Fraction: ")
            v1, v2 = fraction.split("/")
            v1 = int(v1)
            v2 = int(v2)

            if v1 > v2 or v1 < 0 or v2 <= 0:
                raise ValueError

            percentage = convert(fraction)
            per = gauge(percentage)
            print(per)
            break
        except (ValueError, ZeroDivisionError):
            pass

def convert(fraction):
    v1, v2 = map(int, fraction.split("/"))
    result = round((v1 * 100) / v2)
    return result

def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"

if __name__ == "__main__":
    main()
