import inflect

a = inflect.engine()
names = []

while True:
    try:
        name = input("Name: ")
        if name:
            names.append(name)

    except EOFError:
        formatted_names = a.join(names)
        print(f"Adieu, adieu, to {formatted_names}")
        break
