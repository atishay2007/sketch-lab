import unittest

from heavy_hitters import MisraGries


class TestMisraGries(unittest.TestCase):
    def test_finds_majority_and_frequent_items(self):
        mg = MisraGries(k=4)
        stream = ["a"] * 12 + ["b"] * 8 + ["c", "d", "e", "f"]
        for item in stream:
            mg.add(item)

        keys = [k for k, _ in mg.top_items()]
        self.assertIn("a", keys)
        self.assertIn("b", keys)

    def test_invalid_k_raises(self):
        with self.assertRaises(ValueError):
            MisraGries(k=1)


if __name__ == "__main__":
    unittest.main()
