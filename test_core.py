import tempfile
import unittest
from pathlib import Path

from my_stack import Tool, category_counts, load_stack


class StackTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "stack.csv"

    def write_csv(self, content):
        self.path.write_text(content, encoding="utf-8")

    def test_load_trims_fields_and_preserves_order(self):
        self.write_csv('name,category\n Python , Language \n"SQLite, local",Database\n')
        self.assertEqual(load_stack(self.path), [
            Tool("Python", "Language"),
            Tool("SQLite, local", "Database"),
        ])

    def test_duplicate_names_are_case_insensitive(self):
        self.write_csv("name,category\nPython,Language\n python ,Runtime\n")
        with self.assertRaisesRegex(ValueError, "duplicate tool"):
            load_stack(self.path)

    def test_missing_columns_are_rejected(self):
        self.write_csv("name\nPython\n")
        with self.assertRaisesRegex(ValueError, "requires name and category"):
            load_stack(self.path)

    def test_blank_or_missing_values_are_rejected(self):
        for row in [",Language", "Python,  ", "Python"]:
            with self.subTest(row=row):
                self.write_csv("name,category\n" + row + "\n")
                with self.assertRaisesRegex(ValueError, "blank name or category"):
                    load_stack(self.path)

    def test_header_only_catalog_is_empty(self):
        self.write_csv("name,category\n")
        self.assertEqual(load_stack(self.path), [])

    def test_counts_accept_iterators_and_sort_categories(self):
        tools = iter([
            Tool("Python", "Language"),
            Tool("SQLite", "Database"),
            Tool("SQL", "Language"),
        ])
        counts = category_counts(tools)
        self.assertEqual(list(counts.items()), [("Database", 1), ("Language", 2)])
        self.assertEqual(category_counts([]), {})


if __name__ == "__main__":
    unittest.main()
