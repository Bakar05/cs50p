string = input("Greatings:")
str = string.strip()

if "hello" in string.lower():
    print("$0")
elif str.lower().startswith("h"):
    print("$20")
else:
    print("$100")

