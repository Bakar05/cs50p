from twttr import shorten

def main():
    test_vowel_replacement()
    test_upercase()
    test_numbers()
    test_punctuation()

def test_vowel_replacement():
    assert shorten("aeiou") == ""
def test_upercase():
    assert shorten("AEIOU") == ""
def test_numbers():
    assert shorten("12345") == "12345"
def test_punctuation():
    assert shorten("hello, world!") == "hll, wrld!"

if __name__ == "__main__":
    main()

