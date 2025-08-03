from fuel import convert, gauge
import pytest

def main():
    test_convert()
    test_gauge()

def test_convert():
    assert convert("2/3") == 67

    with pytest.raises(ValueError):
        assert convert("dog/cat")
    with pytest.raises(ValueError):
        assert convert("3/2")
    with pytest.raises(ValueError):
        assert convert("-3/2")
    with pytest.raises(ZeroDivisionError):
        assert convert("1/0")

def test_gauge():
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(98) == "98%"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
    assert gauge(73) == "73%"

if __name__ == "__main__":
    main()
