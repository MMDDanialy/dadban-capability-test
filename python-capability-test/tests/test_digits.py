import unittest

from dadban_capability import to_ascii_digits, to_persian_digits


class ToPersianDigitsTests(unittest.TestCase):
    def test_converts_ascii_digits(self):
        self.assertEqual(to_persian_digits("1405"), "\u06f1\u06f4\u06f0\u06f5")

    def test_converts_int(self):
        self.assertEqual(to_persian_digits(2026), "\u06f2\u06f0\u06f2\u06f6")

    def test_keeps_sign_and_separators(self):
        self.assertEqual(to_persian_digits("-12/09"), "-\u06f1\u06f2/\u06f0\u06f9")

    def test_converts_arabic_indic_digits(self):
        self.assertEqual(to_persian_digits("\u0664\u0665\u0666"), "\u06f4\u06f5\u06f6")

    def test_keeps_non_digit_text(self):
        self.assertEqual(to_persian_digits("\u0645\u0627\u062f\u0647 7"), "\u0645\u0627\u062f\u0647 \u06f7")

    def test_empty_string(self):
        self.assertEqual(to_persian_digits(""), "")

    def test_rejects_bool(self):
        with self.assertRaises(TypeError):
            to_persian_digits(True)

    def test_rejects_none(self):
        with self.assertRaises(TypeError):
            to_persian_digits(None)


class ToAsciiDigitsTests(unittest.TestCase):
    def test_converts_persian_digits(self):
        self.assertEqual(to_ascii_digits("\u06f1\u06f4\u06f0\u06f5"), "1405")

    def test_converts_arabic_indic_digits(self):
        self.assertEqual(to_ascii_digits("\u0661\u0662\u0663"), "123")

    def test_round_trip(self):
        original = "09121234567"
        self.assertEqual(to_ascii_digits(to_persian_digits(original)), original)

    def test_rejects_float(self):
        with self.assertRaises(TypeError):
            to_ascii_digits(1.5)


if __name__ == "__main__":
    unittest.main()
