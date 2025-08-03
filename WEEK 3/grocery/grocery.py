grocery = {}

while True:
    try:
        item = input().upper()
        if item:
            grocery[item] = grocery.get(item, 0) + 1

    except EOFError:
        for item in sorted(grocery):
            print(f"{grocery[item]} {item.title().upper()}")
        break
