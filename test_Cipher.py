import pytest
from Cipher import Cipher 

def test_sheehyEncrypt0():
    cipher = Cipher()
    result = cipher.encrypt("ATTACK AT DAWN", "Lemon")
    assert result == "LXFOPV EF RNHR"

def test_sheehyDecrypt0():
    ciper = Cipher()
    result = ciper.decrypt("LXFOPV EF RNHR", "LEMON")
    assert result == "ATTACK AT DAWN"

def test_dowtyEncrypt0():
    cipher = Cipher()
    result = cipher.encrypt("ATTACK AT DAWN", "GREAT")
    assert result == "GKXAVQ RX DTCE"

def test_dowtyyDecrypt0():
    ciper = Cipher()
    result = ciper.decrypt("GKXAVQ RX DTCE", "GREAT")
    assert result == "ATTACK AT DAWN"

def test_dowtyEncrypt1():
    cipher = Cipher()
    result = cipher.encrypt("ATTACK AT DAWN", "HUNGRY")
    assert result == "HNGGTI HN QGNL"

def test_dowtyyDecrypt1():
    ciper = Cipher()
    result = ciper.decrypt("HNGGTI HN QGNL", "HUNGRY")
    assert result == "ATTACK AT DAWN"

def test_dowtyEncrypt2():
    cipher = Cipher()
    result = cipher.encrypt("ATTACK AT DAWN", "BUTTERFLY")
    assert result == "BNMTGB FE BBQG"

def test_dowtyyDecrypt2():
    ciper = Cipher()
    result = ciper.decrypt("BNMTGB FE BBQG", "BUTTERFLY")
    assert result == "ATTACK AT DAWN"

def test_dowtyEncrypt3():
    cipher = Cipher()
    result = cipher.encrypt("ATTACK AT DAWN", "MOUNTAIN")
    assert result == "MHNNVK IG POQA"

def test_dowtyyDecrypt3():
    ciper = Cipher()
    result = ciper.decrypt("MHNNVK IG POQA", "MOUNTAIN")
    assert result == "ATTACK AT DAWN"

def test_raises():
    cipher = Cipher()
    with pytest.raises(ValueError):
        cipher.encrypt("", "LEMON")

def test_raises1():
    cipher = Cipher()
    with pytest.raises(ValueError):
        cipher.encrypt("ATTACK AT DAWN", "")

def test_raises2():
    cipher = Cipher()
    with pytest.raises(ValueError):
        cipher.decrypt("", "")

def test_raises3():
    cipher = Cipher()
    with pytest.raises(ValueError):
        cipher.decrypt("LXFOPV EF RNHR", "")

def test_value():
    cipher = Cipher()
    with pytest.raises(ValueError):
        cipher.encrypt("ATTACK AT DAWN", 1)

def test_value1():
    cipher = Cipher()
    with pytest.raises(ValueError):
        cipher.decrypt("LXFOPV EF RNHR", 1)

def test_value2():
    cipher = Cipher()
    with pytest.raises(ValueError):
        cipher.encrypt("ATTACK AT DAWN", "L3m0n")
    
def test_value3():
    cipher = Cipher()
    with pytest.raises(ValueError):
        cipher.decrypt("LXFOPV EF RNHR", "L3m0n")

def test_dowtyEncrypt4():
    cipher = Cipher()
    result = cipher.encrypt("Cool4Cryptography", "abCD")
    assert result == "Cpqo4Csastpiuaqjb"

def test_dowtyyDecrypt4():
    ciper = Cipher()
    result = ciper.decrypt("Cpqo4Csastpiuaqjb", "abCD")
    assert result == "Cool4Cryptography"