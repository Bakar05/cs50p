from plates import is_valid

def main():
    test_max_min()
    test_beginning()
    test_middle()
    test_end()
    test_special_character()

def test_max_min():
    assert is_valid("AB") == True
    assert is_valid("Samuel") == True
    assert is_valid("A") == False
    assert is_valid("Jonathan") == False

def test_beginning():
    assert is_valid("B3") == False
    assert is_valid("3B") == False
    assert is_valid("44") == False

def test_middle():
    assert is_valid("XY789Z") == False

def test_end():
    assert is_valid("CS50") == True
    assert is_valid("CS05") == False

def test_special_character():
    assert is_valid("CS5.0") == False
    assert is_valid("CS50!") == False
