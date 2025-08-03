import re

def main():
    print(count(input("Text: ")))

def count(s):
    pattern = r'\bum\b'
    num_of_um = re.findall(pattern, s, re.IGNORECASE)

    return len(num_of_um)

if __name__ == "__main__":
    main()
