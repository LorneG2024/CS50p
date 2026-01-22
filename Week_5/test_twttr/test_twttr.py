from twttr import shorten
import sys


def test_shorten():
    assert shorten("MonkeyTest") == "MnkyTst"
    assert shorten("CS50") == "CS50"
    assert shorten("22") == "22"
    assert shorten("Apple a day keeps ppl away") == "ppl  dy kps ppl wy"
    assert shorten("!?#,:,") == "!?#,:,"


if __name__ == "__main__":
    main()
