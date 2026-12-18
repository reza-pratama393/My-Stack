# My-Stack

Small notes and helpers for a personal development-tool catalog.

Maintained by Kirana Chen — Balikpapan.

## Format

Keep tools in a UTF-8 CSV with these columns:

```csv
name,category
Python,Language
SQLite,Database
Git,Version control
```

- Whitespace around values is trimmed.
- Names must be unique, ignoring case.
- Blank names or categories raise `ValueError`.
- Extra columns are ignored; category labels are case-sensitive.
- A header-only file is a valid empty catalog.

## Use

Python 3.9+, standard library only. Run from the repository root:

```python
from my_stack import category_counts, load_stack

tools = load_stack("stack.csv")
print(category_counts(tools))
```

Create `stack.csv` using the format above; it is not bundled.

## Tests

```sh
python -m unittest -v
```

Tests use temporary directories and do not depend on the clock or timezone.
