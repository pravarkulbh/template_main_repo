import pytest
from src.services.calc import *

def test_add():
    result = add(2, 2)
    assert result == 4

def test_multiply():
    result = multiply(2, 2)
    assert result == 4