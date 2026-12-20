import unittest

from exercises.csv_records import parse_csv_records


class CsvTests(unittest.TestCase):
    def test_quotes_commas_newlines_and_unicode(self):
        records = parse_csv_records('name,note\r\nDuy,"xin chào,\nViệt Nam"\r\n')
        self.assertEqual(records, [{"name": "Duy", "note": "xin chào,\nViệt Nam"}])

    def test_bom_blank_lines_and_empty_fields(self):
        self.assertEqual(parse_csv_records('\ufeffa,b\n\n1,\n'), [{"a": "1", "b": ""}])
        self.assertEqual(parse_csv_records(""), [])
        self.assertEqual(parse_csv_records("a,b\n"), [])

    def test_invalid_headers(self):
        for document in ["a,a\n1,2", "a, \n1,2", "\n"]:
            with self.subTest(document=document), self.assertRaises(ValueError):
                parse_csv_records(document)

    def test_wrong_width_and_broken_quotes(self):
        for document in ['a,b\n1', 'a,b\n1,2,3', 'a\n"unterminated']:
            with self.subTest(document=document), self.assertRaises(ValueError):
                parse_csv_records(document)

    def test_text_required(self):
        with self.assertRaises(ValueError):
            parse_csv_records(None)


if __name__ == "__main__":
    unittest.main()
