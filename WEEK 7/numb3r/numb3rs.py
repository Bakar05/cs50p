import re

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    pattern = r"^\d+\.\d+\.\d+\.\d+$"
    
    if re.match(pattern, ip):
        address = ip.split(".")
        if len(address) != 4:
            return False
        for value in address:
            if not value.isdigit():
                return False
            elif int(value) < 0 or int(value) > 255:
                return False
            elif value != str(int(value)):
                return False
        return True
    return False

if __name__ == "__main__":
    main()
