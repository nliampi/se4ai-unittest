"""Unit tests for rational.py.

Add your tests here: at least one for every public method of Rational.
"""
from rational import Rational


def test_add():
    x = Rational(1, 2)
    y = Rational(1, 4)

    result = x.add(y)

    assert result.numerator == 3
    assert result.denominator == 4
    
def test_subtract():
    x = Rational(3, 4)
    y = Rational(1, 4)

    result = x.subtract(y)

    assert result.numerator == 2
    assert result.denominator == 4
    
def test_mult():
    x = Rational(3, 4)
    y = Rational(1, 4)

    result = x.multiply(x,y)

    assert result.numerator == 3
    assert result.denominator == 16
    
def test_divide():
    x = Rational(3, 4)
    y = Rational(1, 4)

    result = x.divide(y)

    assert result.numerator == 3
    assert result.denominator == 1
    
    
    

    
