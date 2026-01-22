from um import count

def test_ums_varied():
    assert count("um") == 1
    assert count("um um um um um") == 5
    assert count("um?") == 1
    assert count("um...") == 1
    assert count("umm...") == 0

def test_um_inside():
    assert count("yummy") == 0
    assert count("hello, um, world") == 1
    assert count("Um, this isn't gum") == 1

def test_um_caps():
    assert count("YUMMY") == 0
    assert count("hello, UM, World") == 1
    assert count("UM, this isn't GUM") == 1
