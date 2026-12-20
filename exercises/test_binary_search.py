import unittest

from exercises.binary_search import lower_bound


class SearchTests(unittest.TestCase):
    def test_duplicates_use_first_position(self):
        self.assertEqual(lower_bound([1, 2, 2, 2, 4], 2), 1)

    def test_empty_and_edges(self):
        for items, target, expected in [([], 3, 0), ([2], 1, 0), ([2], 2, 0), ([2], 3, 1),
                                         ([1, 3, 5], 4, 2), ([1, 3, 5], 8, 3)]:
            with self.subTest(items=items, target=target):
                self.assertEqual(lower_bound(items, target), expected)

    def test_partition_contract_for_many_targets(self):
        items = [-4, -1, -1, 0, 3, 9]
        for target in range(-6, 12):
            position = lower_bound(items, target)
            self.assertTrue(all(item < target for item in items[:position]))
            self.assertTrue(all(item >= target for item in items[position:]))

    def test_strings_and_no_mutation(self):
        items = ["apple", "banana", "pear"]
        self.assertEqual(lower_bound(items, "cherry"), 2)
        self.assertEqual(items, ["apple", "banana", "pear"])


if __name__ == "__main__":
    unittest.main()
