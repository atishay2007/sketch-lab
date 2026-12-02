import unittest

from cuckoo_filter import CuckooFilter


class TestCuckooFilter(unittest.TestCase):
    def test_add_lookup_and_remove(self):
        cf = CuckooFilter(capacity=32, bucket_size=4)
        cf.add("alice")
        cf.add("bob")
        self.assertIn("alice", cf)
        self.assertIn("bob", cf)

        self.assertTrue(cf.remove("alice"))
        self.assertNotIn("alice", cf)
        self.assertIn("bob", cf)

    def test_remove_missing_returns_false(self):
        cf = CuckooFilter(capacity=16, bucket_size=2)
        self.assertFalse(cf.remove("ghost"))

    def test_handles_many_inserts_with_kicks(self):
        cf = CuckooFilter(capacity=64, bucket_size=4)
        inserted = [f"key:{i}" for i in range(150)]
        for k in inserted:
            self.assertTrue(cf.add(k))
        for k in inserted:
            self.assertIn(k, cf)


if __name__ == "__main__":
    unittest.main()
