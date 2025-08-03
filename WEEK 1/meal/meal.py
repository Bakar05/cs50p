def main():
    string = input("What time it is:")
    time = convert(string)

    if (7 <= time < 12):
        print("breakfast time")
    elif(12 <= time <17):
        print("lunch time")
    else:
        print("dinner time")

def convert(time):
    h, m = time.split(":")
    hour = float(h)
    minute = float(m)

    time = hour+minute/60
    return time

if __name__ == "__main__":
    main()
