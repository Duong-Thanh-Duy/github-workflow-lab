import unittest

from exercises.unique_records import unique_records


class UniqueTests(unittest.TestCase):
    def test_first_wins_and_order_is_preserved(self):
        records = [{"id": 2, "name": "first"}, {"id": 1}, {"id": 2, "name": "second"}]
        self.assertEqual(unique_records(iter(records), "id"), records[:2])

    def test_empty_none_and_zero_identifiers(self):
        self.assertEqual(unique_records([], "id"), [])
        self.assertEqual(unique_records([{"id": None}, {"id": 0}, {"id": None}], "id"),
                         [{"id": None}, {"id": 0}])

    def test_output_dictionaries_are_copied(self):
        original = [{"id": 1}]
        unique_records(original, "id")[0]["new"] = True
        self.assertEqual(original, [{"id": 1}])

    def test_invalid_field_and_records(self):
        for records, field in [([], ""), ([], None), ([{}], "id"), ([None], "id"), ([{"id": []}], "id")]:
            with self.subTest(records=records, field=field), self.assertRaises(ValueError):
                unique_records(records, field)


if __name__ == "__main__":
    unittest.main()
