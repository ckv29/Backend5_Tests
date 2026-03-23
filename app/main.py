from typing import Union

numeric = Union[int, float]


class Calculator:

    @staticmethod
    def sum(a : numeric, b : numeric) -> numeric:
        return a + b

    @staticmethod
    def subtract(a : numeric, b : numeric) -> numeric:
        return a - b

    @staticmethod
    def multiply(a : numeric, b : numeric) -> numeric:
        return a * b

    @staticmethod
    def divide(a: numeric, b: numeric) -> numeric:
        return a / b

    @staticmethod
    def is_even(a: numeric) -> bool:
        return a % 2 == 0