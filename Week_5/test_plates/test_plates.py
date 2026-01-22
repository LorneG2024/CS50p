from plates import is_valid

def test_digit_check():
    assert is_valid("SS") == True
    assert is_valid("S") == False
    assert is_valid("FFFFFFFF") == False
    assert is_valid("SSSSSS") == True

def test_check_zero_location():
    assert is_valid("CS50") == True
    assert is_valid("CS05") == False
    assert is_valid("0000") == False
    assert is_valid("00") == False

def test_start_letters():
    assert is_valid("13245") == False
    assert is_valid("44QQ") == False
    assert is_valid("WW45") == True
    assert is_valid("WW45A1") == False
    assert is_valid("WW45A") == False
    assert is_valid("CS") == True
    assert is_valid("1") == False

def test_check_symbols():
    assert is_valid("CS50!") == False
    assert is_valid("1.780") == False


