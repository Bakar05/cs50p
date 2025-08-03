import re

def main():
    print(convert(input("Hours: ")))

def convert(s):
    time = re.search(r"^(\d{1,2})(?::(\d{2}))?\s+(AM|PM)\s+to\s+(\d{1,2})(?::(\d{2}))?\s+(AM|PM)$", s,re.IGNORECASE)

    if time:
        time_parts = list(time.groups())

        if int(time_parts[0]) > 12 or int(time_parts[3]) > 12:
            raise ValueError("Hour value out of range")

        if time_parts[1] is None:
            time_parts[1] = "00"
        if time_parts[4] is None:
            time_parts[4] = "00"

        if int(time_parts[1]) > 59 or int(time_parts[4]) > 59:
            raise ValueError("Minute value out of range")

        if time_parts[2] == 'AM':
            if int(time_parts[0]) == 12:
                lhs_hours = 0
            else:
                lhs_hours = int(time_parts[0])
        else:
            if int(time_parts[0]) == 12:
                lhs_hours = 12
            else:
                lhs_hours = int(time_parts[0]) + 12

        if time_parts[5] == 'AM':
            if int(time_parts[3]) == 12:
                rhs_hours = 0
            else:
                rhs_hours = int(time_parts[3])
        else:
            if int(time_parts[3]) == 12:
                rhs_hours = 12
            else:
                rhs_hours = int(time_parts[3]) + 12

        return f"{lhs_hours:02d}:{time_parts[1]} to {rhs_hours:02d}:{time_parts[4]}"
    else:
        raise ValueError("Invalid time format")

if __name__ == "__main__":
    main()
