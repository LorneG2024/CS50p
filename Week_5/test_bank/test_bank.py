from bank import value

def test_value():
    assert value("hello") == 0
    assert value("HEllo") == 0
    assert value("Hey") == 20
    assert value("Hi") == 20
    assert value("Good Morning") == 100
    assert value("!?#%") == 100
