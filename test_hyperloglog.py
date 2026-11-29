import unittest

from hyperloglog import HyperLogLog


class TestHyperLogLog(unittest.TestCase):
    def test_distinct_count_is_reasonably_accurate(self):
        hll = HyperLogLog(p=10)
        for i in range(1000):
            hll.add(f"user:{i}")
            hll.add(f"user:{i}")  # duplicates should not inflate count

        est = hll.count()
        self.assertGreater(est, 850)
        self.assertLess(est, 1150)

    def test_small_range_correction(self):
        hll = HyperLogLog(p=8)
        for i in range(25):
            hll.add(f"k:{i}")
        est = hll.count()
        self.assertGreaterEqual(est, 20)
        self.assertLessEqual(est, 30)

    def test_invalid_precision_raises(self):
        with self.assertRaises(ValueError):
            HyperLogLog(p=2)


if __name__ == "__main__":
    unittest.main()
