import unittest

from exercises.flatten_lists import flatten_lists


class FlattenTests(unittest.TestCase):
    def test_nested_empty_and_non_list_values(self):
        self.assertEqual(flatten_lists([1, [], [2, [3]], "ab", (4, 5), None]),
                         [1, 2, 3, "ab", (4, 5), None])
        self.assertEqual(flatten_lists([]), [])

    def test_shared_children_are_not_cycles(self):
        child = [1, 2]
        self.assertEqual(flatten_lists([child, child]), [1, 2, 1, 2])

    def test_direct_and_indirect_cycles(self):
        direct = []
        direct.append(direct)
        first, second = [], []
        first.append(second)
        second.append(first)
        for nested in [direct, first]:
            with self.assertRaises(ValueError):
                flatten_lists(nested)

    def test_deep_nesting_avoids_recursion_limit(self):
        nested = ["leaf"]
        for _ in range(3000):
            nested = [nested]
        self.assertEqual(flatten_lists(nested), ["leaf"])

    def test_invalid_root(self):
        with self.assertRaises(ValueError):
            flatten_lists((1, 2))


if __name__ == "__main__":
    unittest.main()
