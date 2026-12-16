import unittest

from main import (add, subtract, multiply, divide, average,
                  parse_number, parse_numbers, format_result,
                  get_help_text, MENU)


class TestOperations(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(-3, 4), -12)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_average(self):
        self.assertEqual(average([1, 2, 3, 4]), 2.5)

    def test_average_single(self):
        self.assertEqual(average([7]), 7)

    def test_average_empty(self):
        with self.assertRaises(ValueError):
            average([])


class TestParsing(unittest.TestCase):
    def test_parse_number_comma(self):
        self.assertEqual(parse_number(" 2,5 "), 2.5)

    def test_parse_number_invalid(self):
        for bad in ("abc", "", "1.2.3", "nan", "inf"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    parse_number(bad)

    def test_parse_numbers(self):
        self.assertEqual(parse_numbers("1 2  3,5"), [1, 2, 3.5])

    def test_parse_numbers_empty(self):
        with self.assertRaises(ValueError):
            parse_numbers("   ")

    def test_parse_numbers_bad_item(self):
        with self.assertRaises(ValueError):
            parse_numbers("1 x 3")


class TestFormat(unittest.TestCase):
    def test_format(self):
        self.assertEqual(format_result(5.0), "5")
        self.assertEqual(format_result(2.5), "2.5")


class TestHelp(unittest.TestCase):
    def test_menu_has_help_item(self):
        self.assertIn("6. Помощь", MENU)

    def test_help_describes_commands(self):
        text = get_help_text()
        self.assertIn("Помощь", text)
        for word in ("Сложение", "Среднее", "Выход"):
            with self.subTest(word=word):
                self.assertIn(word, text)


if __name__ == "__main__":
    unittest.main()
