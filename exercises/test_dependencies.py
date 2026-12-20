import unittest

from exercises.dependencies import order_tasks


class DependencyTests(unittest.TestCase):
    def test_diamond_obeys_all_edges(self):
        graph = {"release": ["test", "docs"], "test": ["build"], "docs": ["build"], "build": []}
        ordered = order_tasks(graph)
        positions = {task: index for index, task in enumerate(ordered)}
        for task, required in graph.items():
            for parent in required:
                self.assertLess(positions[parent], positions[task])

    def test_empty_disconnected_and_duplicate_edges(self):
        self.assertEqual(order_tasks({}), [])
        self.assertEqual(order_tasks({"a": [], "b": [], "c": ["a", "a"]}), ["a", "b", "c"])

    def test_unknown_and_cyclic_edges(self):
        for graph in [{"a": ["missing"]}, {"a": ["a"]}, {"a": ["b"], "b": ["a"]}]:
            with self.subTest(graph=graph), self.assertRaises(ValueError):
                order_tasks(graph)

    def test_names_and_collection_are_validated(self):
        for graph in [{"": []}, {1: []}, {"a": "a"}]:
            with self.subTest(graph=graph), self.assertRaises(ValueError):
                order_tasks(graph)

    def test_large_chain_does_not_recurse(self):
        graph = {str(index): [str(index - 1)] if index else [] for index in range(2000)}
        self.assertEqual(order_tasks(graph), list(graph))


if __name__ == "__main__":
    unittest.main()
