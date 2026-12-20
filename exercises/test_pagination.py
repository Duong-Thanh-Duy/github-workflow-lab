import unittest
from dataclasses import FrozenInstanceError

from exercises.pagination import paginate


class PaginationTests(unittest.TestCase):
    def test_partial_last_page(self):
        page = paginate(41, page=2, size=20)
        self.assertEqual((page.total_pages, page.offset, page.has_next), (3, 20, True))
        self.assertFalse(paginate(41, page=3).has_next)

    def test_empty_and_out_of_range_do_not_rewrite_request(self):
        self.assertEqual(paginate(0).total_pages, 0)
        page = paginate(4, page=8, size=2)
        self.assertEqual((page.number, page.offset, page.has_next), (8, 14, False))

    def test_bounds_and_types(self):
        for kwargs in [{"total_items": -1}, {"page": 0}, {"size": 101},
                       {"size": True}, {"max_size": 0}, {"page": 1.5}]:
            arguments = {"total_items": 10, **kwargs}
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                paginate(**arguments)

    def test_custom_cap_and_immutable_metadata(self):
        page = paginate(1000, size=200, max_size=200)
        self.assertEqual(page.total_pages, 5)
        with self.assertRaises(FrozenInstanceError):
            page.number = 2


if __name__ == "__main__":
    unittest.main()
