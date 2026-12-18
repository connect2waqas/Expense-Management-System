import unittest
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
from expense_tracker.utils.paths import (get_project_root,
                                         get_data_directory,
                                         get_transaction_file,
                                         get_budget_file,
                                         ensure_data_directory)


class TestPaths(unittest.TestCase):


    def test_get_project_root_returns_path(self):
        result = get_project_root()
        self.assertIsInstance(result, Path)

    def test_get_project_root_is_directory(self):
        root = get_project_root()
        self.assertTrue(root.is_dir())

    def test_get_data_directory(self):
        actual = get_data_directory()
        expected = get_project_root() / "data"
        self.assertEqual(actual,expected)


    def test_get_transaction_file(self):
        actual = get_transaction_file()
        expected = get_data_directory() / "transactions.json"
        self.assertEqual(actual,expected)


    def test_get_budget_file(self):
        actual = get_budget_file()
        expected = get_data_directory() / "budgets.json"
        self.assertEqual(actual,expected)


    def test_ensure_data_directory(self):
        with TemporaryDirectory() as temp_dir:
            test_directory = Path(temp_dir) / "data"
            with patch("expense_tracker.utils.paths.get_data_directory",
                       return_value = test_directory):
                result = ensure_data_directory()

                self.assertEqual(test_directory,result)
                self.assertTrue(test_directory.is_dir())
