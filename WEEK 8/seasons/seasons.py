from datetime import date
import inflect
import sys

def convert(birthdate):
    minutes = (date.today() - birthdate).days * 24 * 60
    words = inflect.engine().number_to_words(minutes, andword="")
    return words

def main():
    try:
        birthdate_str = input("Date of Birth (YYYY-MM-DD): ")
        birthdate = date.fromisoformat(birthdate_str)

        if birthdate > date.today():
            raise ValueError

        words = convert(birthdate)
        print(f"{words.capitalize()} minutes")

    except ValueError:
        sys.exit("Invalid Date")

if __name__ == "__main__":
    main()
