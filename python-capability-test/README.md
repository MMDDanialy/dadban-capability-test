# python-capability-test

A minimal Python project created to test whether Infinall can create files and commits in a GitHub repository through its GitHub connection.

It is not part of the main DADBAN project.

## What it contains

- `dadban_capability/digits.py`: two functions
  - `to_persian_digits(value)`: converts ASCII and Arabic-Indic digits to Persian digits
  - `to_ascii_digits(value)`: converts Persian and Arabic-Indic digits to ASCII digits
- `tests/test_digits.py`: 12 unit tests using the standard library `unittest`

No external dependencies are required. Python 3.10 or newer.

## Run

```bash
cd python-capability-test
python -c "from dadban_capability import to_persian_digits; print(to_persian_digits('1405'))"
```

Expected output: `۱۴۰۵`

## Test

With the standard library only:

```bash
cd python-capability-test
python -m unittest discover -s tests -t . -v
```

Or with pytest, if installed:

```bash
cd python-capability-test
python -m pytest -v
```

## Test status

The tests were written but NOT executed by the author of the commit, because the authoring environment had GitHub API access but no shell or Python runtime. Run the commands above locally or in CI to get real results.
