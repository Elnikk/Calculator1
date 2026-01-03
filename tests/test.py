import pytest

from app.calculator import Calculator

class Testcalc:

    def setup_method(self):
        self.calc = Calculator()

    def test_adding_success(self):
        assert self.calc.adding(2,3) == 5

    def test_subtracting_success(self):
        assert self.calc.subtraction(7,4) == 3

    def test_division_success(self):
        assert self.calc.division(6,3) == 2

    def test_multiply_success(self):
        assert self.calc.multiply(3,3) == 9