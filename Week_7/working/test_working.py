from working import convert
import pytest

def test_min():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("5:00 PM to 9:00 AM") == "17:00 to 09:00"
    assert convert("5:30 PM to 9:30 AM") == "17:30 to 09:30"
    assert convert("5:30 PM to 12:30 AM") == "17:30 to 00:30"

def test_hrs():
    assert convert("11 AM to 2 PM") == "11:00 to 14:00"
    assert convert("6:00 PM to 1:00 AM") == "18:00 to 01:00"
    assert convert("5:00 PM to 12 AM") == "17:00 to 00:00"

def test_errors():
    with pytest.raises(ValueError):
        convert("4/3")
    with pytest.raises(ValueError):
        convert("12:60 AM to 3:67 PM")
    with pytest.raises(ValueError):
        convert("15:00 PM - 14:00 AM")
    with pytest.raises(ValueError):
        convert("12:43 AM to 43:00 AM")
    with pytest.raises(ValueError):
        convert("12:43 AM and 13:00 PM")
    with pytest.raises(ValueError):
        convert("12:43 am to 3:00 pm")

