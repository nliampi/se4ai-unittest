"""Unit tests for rational.py.

Add your tests here: at least one for every public method of Rational.
"""
from rational import IllegalRationalError, Rational

def test_reduces_to_simplest_form():
    r = Rational(2, 4)
    assert r.numerator == 1
    assert r.denominator == 2

def test_zero_denominator_is_rejected():        # expect an exception
    with pytest.raises(IllegalRationalError):
        Rational(1, 0)

@pytest.mark.parametrize("numerator, denominator, expected", [   # one test, many inputs
    (1, 2, "1/2"),
    (5, 1, "5"),
])
def test_str(numerator, denominator, expected):
    assert str(Rational(numerator, denominator))  == expected
    
def test_add():
    x = Rational(1, 2)
    y = Rational(1, 4)

    result = x.add(y)

    assert result.numerator == 3
    assert result.denominator == 4
    
def test_subtract():
    x = Rational(5, 7)
    y = Rational(4, 7)

    result = x.subtract(y)

    assert result.numerator == 1
    assert result.denominator == 7
    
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
    

    
    
    

    
