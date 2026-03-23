import unittest
from parameterized import parameterized
from app.main import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self) -> None:
        self.calc = Calculator()


    def tearDown(self) -> None:
        ...

    @parameterized.expand(
        [
            ("positive even",20,1),
            ("positive not even", 19, 0),
            ("negative even", 4, 1),
            ("negative not even", -3, 0),
            ("zero", 0, 1),

        ]
    )
    def tests_even(self,name,a,expected_result):
        actual_result = self.calc.is_even(a)
        self.assertEqual(expected_result, actual_result)


    def test_sum_int(self):
        a = 2
        b = 4
        expected_result = 6

        actual_result = self.calc.sum(a, b)

        self.assertEqual(expected_result, actual_result)


    def test_sum_float(self):
        a = 2.6
        b = 11.1
        expected_result = 13.7
        actual_result = self.calc.sum(a, b)
        self.assertEqual(expected_result, actual_result)

    def test_subtract_int(self):
        a = 12
        b = 7
        expected_result = 5
        actual_result = self.calc.subtract(a, b)
        self.assertEqual(expected_result, actual_result)


    def test_multiply_int(self):
        a = 4
        b = 7
        expected_result = 28
        actual_result = self.calc.multiply(a, b)
        self.assertEqual(expected_result, actual_result)


    def test_divide_int(self):
        a = 18
        b = 6
        expected_result = 3
        actual_result = self.calc.divide(a, b)
        self.assertEqual(expected_result, actual_result)


    def test_Zero_division(self):
        a = 6
        b = 0
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(a, b)


if __name__ == "__main__":
    unittest.main()