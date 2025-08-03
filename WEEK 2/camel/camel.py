string = input("camelCase:")
output = ""

for char in string:
    if char.isupper():
        output += "_"
        output +=char.lower()
    else:
        output += char

print(output)

