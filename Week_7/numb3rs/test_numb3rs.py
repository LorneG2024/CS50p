from numb3rs import validate

def test_true():
    assert validate("1.2.3.4")==True
    assert validate("255.255.255.255")==True

def test_false():
    assert validate("75")==False
    assert validate("75.2")==False
    assert validate("75.2.3")==False
    assert validate("275.8.8.8")==False
    assert validate("205.8.288.8")==False
    assert validate("205.288.88.8")==False
    assert validate("205.88.88.288")==False
