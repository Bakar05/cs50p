str = input("File name:")
string = str.lower()

if ".gif" in string.strip():
    print("image/gif")
elif ".jpg" in string.strip() or ".jpeg" in string.strip():
    print("image/jpeg")
elif ".png" in string.strip():
    print("image/png")
elif ".pdf" in string.strip():
    print("application/pdf")
elif ".txt" in string.strip():
    print("text/plain")
elif ".zip" in string.strip():
    print("application/zip")
else:
    print("application/octet-stream")

