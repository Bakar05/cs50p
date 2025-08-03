from um import count  # Import the count function from your um.py file

def main():
    test_basic_um()
    test_multiple_ums()
    test_um_at_beginning_and_end()
    test_case_insensitive()
    test_not_part_of_word()
    test_no_um()
def test_basic_um():
    assert count("hello, um, world") == 1
    assert count("this is um") == 1

def test_multiple_ums():
    assert count("um... um... are you there?") == 2

def test_um_at_beginning_and_end():
    assert count("Um, yes, I understand.") == 1
    assert count("I was just thinking, um.") == 1

def test_case_insensitive():
    assert count("this is um") == 1
    assert count("and then UM") == 1
    assert count("a little uM here") == 1

def test_not_part_of_word():
    assert count("yummy") == 0
    assert count("album is a type of record") == 0

def test_no_um():
    assert count("") == 0
    assert count("just some regular text") == 0

if __name__ == "__main__":
    main()
