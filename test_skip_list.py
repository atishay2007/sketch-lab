import unittest

from skip_list import SkipList


class TestSkipList(unittest.TestCase):
    def test_insert_get_and_overwrite(self):
        sl = SkipList(seed=42)
        sl.insert(10, "a")
        sl.insert(5, "b")
        sl.insert(20, "c")

        self.assertEqual(len(sl), 3)
        self.assertEqual(sl.get(10), "a")
        self.assertEqual(sl.get(5), "b")
        self.assertEqual(sl.get(20), "c")
        self.assertIsNone(sl.get(99))
        self.assertIn(10, sl)
        self.assertNotIn(99, sl)

        sl.insert(10, "updated")
        self.assertEqual(len(sl), 3)
        self.assertEqual(sl.get(10), "updated")

    def test_sorted_iteration_and_range_query(self):
        sl = SkipList(seed=7)
        for k in [30, 10, 50, 20, 40]:
            sl.insert(k, k * 2)

        self.assertEqual(
            list(sl),
            [(10, 20), (20, 40), (30, 60), (40, 80), (50, 100)],
        )
        self.assertEqual(
            sl.range_query(15, 40),
            [(20, 40), (30, 60), (40, 80)],
        )
        self.assertEqual(sl.range_query(45, 10), [])

    def test_delete_existing_and_missing(self):
        sl = SkipList(seed=13)
        for k in range(25):
            sl.insert(k, str(k))

        self.assertFalse(sl.delete(999))
        self.assertTrue(sl.delete(0))
        self.assertTrue(sl.delete(12))
        self.assertTrue(sl.delete(24))
        self.assertFalse(sl.delete(12))

        self.assertEqual(len(sl), 22)
        self.assertNotIn(0, sl)
        self.assertNotIn(12, sl)
        self.assertNotIn(24, sl)
        keys = [k for k, _ in sl]
        self.assertEqual(keys, sorted(keys))

    def test_invalid_params(self):
        with self.assertRaises(ValueError):
            SkipList(max_level=0)
        with self.assertRaises(ValueError):
            SkipList(p=0.0)
        with self.assertRaises(ValueError):
            SkipList(p=1.0)


if __name__ == "__main__":
    unittest.main()
