import pytest
from jar import Jar

def test_init():
    jar = Jar(10)
    assert jar._maximum_cookies == 10
    assert jar._num_of_cookies == 0
    with pytest.raises(ValueError):
        Jar(-3)
    with pytest.raises(ValueError):
        Jar("120")

def test_str():
    jar = Jar(5)
    jar.deposit(2)
    assert str(jar) == "🍪🍪"

def test_deposit():
    jar = Jar(6)
    jar.deposit(2)
    assert jar.size == 2
    jar.deposit(4)
    assert jar.size == 6
    with pytest.raises(ValueError):
        jar.deposit(2)
    with pytest.raises(ValueError):
        jar.deposit(-1)

def test_withdraw():
    jar = Jar(8)
    jar.deposit(7)
    jar.withdraw(1)
    assert jar.size == 6
    with pytest.raises(ValueError):
        jar.withdraw(7)
    with pytest.raises(ValueError):
        jar.withdraw(-1)  
