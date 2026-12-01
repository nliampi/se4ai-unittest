"""Unit tests for rational.py.

Add your tests here: at least one for every public method of Rational.
"""
import pytest
from rational import IllegalRationalError, Rational

def test_constructor_type_error_is_raised_for_non_ints():        # expect an exception
    with pytest.raises(TypeError):
        Rational(1.5, 2)
    with pytest.raises(TypeError):
        Rational(1, "2")

def test_constructor_zero_denominator_is_rejected():        # expect an exception
    with pytest.raises(IllegalRationalError):
        Rational(1, 0)

def test_constructor_zero_numerator():
    r = Rational(0,5)
    assert r.numerator == 0
    assert r.denominator == 1

@pytest.mark.parametrize("numerator, denominator, result_numerator, result_denominator", [   # one test, many inputs
    (2, 4, 1, 2),
    (5, 1, 5, 1),
    (-2, 4, -1, 2),
    (2, -4, -1, 2),
    (-2, -4, 1, 2),
])
def test_reduces_to_simplest_form(numerator, denominator, result_numerator, result_denominator):
    r = Rational(numerator, denominator)
    assert r.numerator == result_numerator
    assert r.denominator == result_denominator
    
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

    result = x.multiply(y)

    assert result.numerator == 3
    assert result.denominator == 16
    
def test_divide():
    x = Rational(3, 4)
    y = Rational(1, 4)

    result = x.divide(y)

    assert x == Rational(3, 4)  # check that x is unchanged
    assert result.numerator == 3
    assert result.denominator == 1

def test_divide_by_zero_raises():
    x = Rational(3, 4)
    y = Rational(0, 1)

    with pytest.raises(ZeroDivisionError):
        x.divide(y)

def test_eq():
    x = Rational(1, 2)
    y = Rational(2, 4)
    z = Rational(3, 4)
    w = Rational(1, 3)
    assert x == y
    assert not (x == z)
    assert not (x == 0.5)
    assert not (x == w)

@pytest.mark.parametrize("numerator, denominator, expected", [   # one test, many inputs
    (1, 2, "1/2"),
    (5, 1, "5"),
])
def test_str(numerator, denominator, expected):
    assert str(Rational(numerator, denominator))  == expected

