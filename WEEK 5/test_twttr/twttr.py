def main():
    string = input("Input:")
    output = shorten(string)
    print(output)

def shorten(word):
    output = ""
    for char in word:
        if char.lower() in ("a", "e", "i", "o", "u"):
            output += ""
        else:
            output += char
            
    return output
if __name__ == "__main__":
    main()
