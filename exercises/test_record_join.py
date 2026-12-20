import unittest

from exercises.record_join import left_join


class JoinTests(unittest.TestCase):
    def test_order_duplicates_on_left_and_missing_match(self):
        left = [{"id": 2}, {"id": 1}, {"id": 2}, {"id": 3}]
        right = [{"id": 1, "name": "a"}, {"id": 2, "name": "b"}]
        joined = left_join(left, iter(right), "id")
        self.assertEqual([pair[0]["id"] for pair in joined], [2, 1, 2, 3])
        self.assertEqual([pair[1] and pair[1]["name"] for pair in joined], ["b", "a", "b", None])

    def test_output_dictionaries_are_shallow_copies(self):
        left, right = [{"id": 1}], [{"id": 1, "name": "a"}]
        joined = left_join(left, right, "id")
        joined[0][0]["new"] = 2
        joined[0][1]["name"] = "changed"
        self.assertEqual((left, right), ([{"id": 1}], [{"id": 1, "name": "a"}]))

    def test_empty_inputs(self):
        self.assertEqual(left_join([], [], "id"), [])
        self.assertEqual(left_join([{"id": 0}], [], "id"), [({"id": 0}, None)])

    def test_invalid_or_duplicate_keys(self):
        for left, right in [([], [{"id": 1}, {"id": 1}]), ([{}], []),
                            ([{"id": None}], []), ([], [{"id": []}]), ([{"id": []}], [])]:
            with self.subTest(left=left, right=right), self.assertRaises(ValueError):
                left_join(left, right, "id")


if __name__ == "__main__":
    unittest.main()
