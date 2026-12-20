import unittest

from exercises.nested_path import get_path


class PathTests(unittest.TestCase):
    def test_mixed_keys_indexes_and_literal_dots(self):
        document = {"a.b": [{"name": "Duy"}]}
        self.assertEqual(get_path(document, ["a.b", 0, "name"]), "Duy")
        self.assertIs(get_path(document, []), document)

    def test_none_is_a_value_and_missing_supports_default(self):
        self.assertIsNone(get_path({"a": None}, ["a"], "missing"))
        self.assertEqual(get_path({"a": []}, ["a", 1], "missing"), "missing")
        self.assertIsNone(get_path({}, ["a"], None))

    def test_missing_negative_and_wrong_container(self):
        for document, path in [({}, ["x"]), ([1], [-1]), ({"a": 1}, ["a", "b"]), ([1], ["0"])]:
            with self.subTest(path=path), self.assertRaises(KeyError):
                get_path(document, path)

    def test_reject_expression_strings_and_boolean_indexes(self):
        for path in ["a[0]", [True], [1.5]]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                get_path([], path)


if __name__ == "__main__":
    unittest.main()
