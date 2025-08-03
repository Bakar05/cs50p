import validators
import sys

def main():
    email = validator(input("Email Address: "))

def validator(email):
    if validators.email(email):
        print("Valid")
    else:
        print("Invalid")

if __name__ == "__main__":
    main()
