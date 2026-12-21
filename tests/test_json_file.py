import json
import tempfile
import unittest

from pathlib import Path

from expense_tracker.storage.json_file import (
    initialize_json_file,
    read_json_file,
    write_json_file
)


class TestJsonFile(unittest.TestCase):

    def test_initialize_creates_missing_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "data" / "transactions.json"
            initialize_json_file(file_path)
            self.assertTrue(file_path.exists())

    def test_initialize_creates_empty_json_list(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"
            initialize_json_file(file_path)
            with file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)
            self.assertEqual(data, [])

    def test_initialize_does_not_overwrite_existing_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"
            file_path.write_text('[{"transaction_id": 1}]', encoding="utf-8")
            initialize_json_file(file_path)
            data = json.loads(file_path.read_text(encoding="utf-8"))
            self.assertEqual(data, [{"transaction_id": 1}])

    def test_read_creates_missing_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"
            data = read_json_file(file_path)
            self.assertEqual(data, [])
            self.assertTrue(file_path.exists())

    def test_read_returns_json_data(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"

            expected_data = [
                {
                    "transaction_id": 1,
                    "amount": "1500.00",
                    "category": "Food"
                }
            ]

            file_path.write_text(
                json.dumps(expected_data),
                encoding="utf-8"
            )

            data = read_json_file(file_path)

            self.assertEqual(data, expected_data)

    def test_read_rejects_json_object_instead_of_list(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"
            file_path.write_text('{"transaction_id": 1}', encoding="utf-8")

            with self.assertRaises(ValueError):
                read_json_file(file_path)

    def test_read_raises_error_for_corrupted_json(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"
            corrupted_data = '[{"transaction_id": 1'
            file_path.write_text(corrupted_data, encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                read_json_file(file_path)
            self.assertEqual(
                file_path.read_text(encoding="utf-8"),corrupted_data)
            
    def test_write_creates_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "data" / "transactions.json"
            data = [{"transaction_id": 1, "amount": "1500.00"}]
            write_json_file(file_path, data)
            self.assertTrue(file_path.exists())

    def test_write_saves_data_as_valid_json(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"
            expected_data = [
                {
                    "transaction_id": 1,
                    "amount": "1500.00",
                    "category": "Food"
                }
            ]
            write_json_file(file_path, expected_data)
            with file_path.open("r", encoding="utf-8") as file:
                actual_data = json.load(file)
            self.assertEqual(actual_data, expected_data)
    def test_write_replaces_existing_json_data(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"
            old_data = [{"transaction_id": 1, "amount": "500.00"}]
            new_data = [{"transaction_id": 2, "amount": "1500.00"}]
            write_json_file(file_path, old_data)
            write_json_file(file_path, new_data)
            with file_path.open("r", encoding="utf-8") as file:
                actual_data = json.load(file)
            self.assertEqual(actual_data, new_data)

if __name__ == "__main__":
    unittest.main()
