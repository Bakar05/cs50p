import sys
import csv

try:
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    if not input_file.endswith(".csv") or not output_file.endswith(".csv"):
        sys.exit("Not a CSV file")

    data = []

    with open(input_file, "r", newline="") as infile:
        reader = csv.DictReader(infile)
        for row in reader:
            last, first = row["name"].split(",")
            data.append({"first": first.strip(), "last": last.strip(), "house": row["house"]})

    with open(output_file, "w", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
        writer.writeheader()
        writer.writerows(data)

except FileNotFoundError:
    sys.exit("File does not exist")
