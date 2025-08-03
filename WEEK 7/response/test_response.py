import validators

def test_email_validation():
    assert "test@example.com" == "valid"
    assert "test+tag@example.com" == "valid"
    assert "test" == "invalid"
    assert "test@example..com" == "invalid"

if __name__ == "__main__":
    test_email_validation()

