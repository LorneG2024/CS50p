from seasons import collect_birthday, convert_minutes
import datetime
import pytest

def test_collect_birthday():
    assert collect_birthday("2025-02-02") == datetime.date(2025, 2, 2)
    with pytest.raises(SystemExit):
        collect_birthday("Jan 01 2025")

def test_convert_minutes():
    assert convert_minutes(1) == "One thousand, four hundred forty minutes"
    with pytest.raises(SystemExit):
        convert_minutes("Jan 01 2025")
