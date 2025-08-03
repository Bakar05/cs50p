import sys
import pandas as pd
from tabulate import tabulate

try:
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")

    df = pd.read_csv(filename)
    print(tabulate(df, headers='keys', tablefmt="grid", showindex=False))

except FileNotFoundError:
    sys.exit("File does not exist")
