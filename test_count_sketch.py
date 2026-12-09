import unittest

from count_sketch import CountSketch


class TestCountSketch(unittest.TestCase):
    def test_estimates_heavy_and_zero_counts(self):
        cs = CountSketch(width=128, depth=7)
        for _ in range(50):
            cs.add("alpha")
        for _ in range(10):
            cs.add("beta")

        self.assertEqual(cs.estimate("alpha"), 50)
        self.assertEqual(cs.estimate("beta"), 10)
        self.assertEqual(cs.estimate("unseen"), 0)

    def test_invalid_dimensions_raise(self):
        with self.assertRaises(ValueError):
            CountSketch(width=0, depth=3)


if __name__ == "__main__":
    unittest.main()
