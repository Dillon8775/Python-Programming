import unittest
import json
import os

from proj2.readers import JSONReader

class TestJSONReader(unittest.TestCase):

    def setUp(self):
        self.filename = "test_data.json"
        self.test_data = {
            "name": "Dillon",
            "age": 19,
            "active": True
        }

        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.test_data, file)

        self.reader = JSONReader(self.filename)

    def tearDown(self):
        if os.path.exists(self.filename):
            os.remove(self.filename)

    def test_read(self):
        result = self.reader.read()
        self.assertEqual(result, self.test_data)

    def test_read_returns_dictionary(self):
        result = self.reader.read()
        self.assertIsInstance(result, dict)

    def test_filename(self):
        self.assertEqual(self.reader.filename, self.filename)


if __name__ == "__main__":
    unittest.main()