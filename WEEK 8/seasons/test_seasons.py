from seasons import convert
from datetime import date

def main():
    test_convert_to_minutes_regular()
    test_convert_to_minutes_today()

def test_convert_to_minutes_regular():
    assert "million" in convert(date(2020, 1, 1)).lower()

def test_convert_to_minutes_today():
    assert convert(date.today()).lower().startswith("zero")

if __name__ == "__main__":
    main()
