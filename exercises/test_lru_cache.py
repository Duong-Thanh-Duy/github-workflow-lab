import unittest

from exercises.lru_cache import LruCache


class CacheTests(unittest.TestCase):
    def test_reads_promote_entries_before_eviction(self):
        cache = LruCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), 1)
        cache.put("c", 3)
        self.assertEqual(cache.items(), (("a", 1), ("c", 3)))
        self.assertEqual(cache.get("b", "missing"), "missing")

    def test_updates_promote_without_extra_eviction(self):
        cache = LruCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("a", 3)
        self.assertEqual(cache.items(), (("b", 2), ("a", 3)))

    def test_none_values_and_instance_isolation(self):
        first, second = LruCache(1), LruCache(1)
        first.put("a", None)
        self.assertIsNone(first.get("a", "missing"))
        self.assertEqual(second.get("a", "missing"), "missing")

    def test_capacity_validation(self):
        for capacity in [0, -1, True, 1.5]:
            with self.subTest(capacity=capacity), self.assertRaises(ValueError):
                LruCache(capacity)


if __name__ == "__main__":
    unittest.main()
