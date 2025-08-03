from numb3rs import validate

def main():
    test_validate()

def test_validate():
    assert validate("192.168.0.1") == True
    assert validate("255.255.255.255") == True
    assert validate("0.0.0.0") == True
    assert validate("192.168.0.1.1") == False
    assert validate("192.168.0.256") == False
    assert validate("192.168.0.-1") == False
    assert validate("192.168.0.a") == False
    assert validate("") == False
    assert validate("hello world") == False


if __name__ == "__main__":
    test_validate()

