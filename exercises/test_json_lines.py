import unittest

from exercises.json_lines import parse_json_lines


class JsonLinesTests(unittest.TestCase):
    def test_objects_unicode_and_blank_lines(self):
        self.assertEqual(parse_json_lines('\n{"name":"Duy"}\r\n  \n{"city":"Hà Nội"}'),
                         [{"name": "Duy"}, {"city": "Hà Nội"}])
        self.assertEqual(parse_json_lines(" \n"), [])

    def test_invalid_records_have_line_numbers(self):
        for line in ['[]', 'null', '{broken}', '{"a":1,"a":2}', '{"a":{"b":1,"b":2}}', '{"a":NaN}']:
            with self.subTest(line=line), self.assertRaisesRegex(ValueError, "line 2"):
                parse_json_lines('{}\n' + line)

    def test_bounds(self):
        self.assertEqual(parse_json_lines('{}\n', max_records=1), [{}])
        with self.assertRaises(ValueError):
            parse_json_lines('{}\n{}', max_records=1)

    def test_argument_types(self):
        for document, limit in [(None, 1), ("", 0), ("", True)]:
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                parse_json_lines(document, limit)


if __name__ == "__main__":
    unittest.main()
