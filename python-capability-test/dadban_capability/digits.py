"""Conversion between ASCII, Persian and Arabic-Indic digits.

Only digits are converted. Every other character, including signs,
separators and letters, is returned unchanged.
"""

ASCII_DIGITS = "0123456789"
PERSIAN_DIGITS = "\u06f0\u06f1\u06f2\u06f3\u06f4\u06f5\u06f6\u06f7\u06f8\u06f9"
ARABIC_INDIC_DIGITS = "\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669"

_TO_PERSIAN = str.maketrans(ASCII_DIGITS + ARABIC_INDIC_DIGITS, PERSIAN_DIGITS * 2)
_TO_ASCII = str.maketrans(PERSIAN_DIGITS + ARABIC_INDIC_DIGITS, ASCII_DIGITS * 2)


def _validate(value):
    # bool is a subclass of int; reject it explicitly.
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise TypeError("value must be str or int, got %s" % type(value).__name__)
    return str(value)


def to_persian_digits(value):
    """Return value as text with ASCII and Arabic-Indic digits shown as Persian digits."""
    return _validate(value).translate(_TO_PERSIAN)


def to_ascii_digits(value):
    """Return value as text with Persian and Arabic-Indic digits shown as ASCII digits."""
    return _validate(value).translate(_TO_ASCII)
