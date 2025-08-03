months = [
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December"
        ]
while True:
    try:
        string = input("Date: ")
        if "/" in string:
            month, day, year = string.split("/")
            month = int(month)
            day = int(day)
            year = int(year)
        elif "," not in string:
            raise ValueError
        else:
            parts = string.replace(",", "").split()
            month = months.index(parts[0]) + 1
            day = int(parts[1])
            year = int(parts[2])
        if (month > 12 or day > 31 or year > 2025):
            raise ValueError

        print(f"{year:04d}-{month:02d}-{day:02d}")
        break
    except (IndexError, ValueError):
        pass

