import hashlib
import random


class CuckooFilter:
    """Minimal pure-Python Cuckoo filter supporting add, lookup, and delete."""

    def __init__(self, capacity=64, bucket_size=4, max_kicks=200):
        if capacity <= 0 or bucket_size <= 0:
            raise ValueError("capacity and bucket_size must be positive")
        self.capacity = capacity
        self.bucket_size = bucket_size
        self.max_kicks = max_kicks
        self.buckets = [[] for _ in range(capacity)]
        self._rng = random.Random(42)

    def _fingerprint(self, item):
        digest = hashlib.sha256(str(item).encode("utf-8")).digest()
        fp = int.from_bytes(digest[:2], "big")
        return fp if fp != 0 else 1

    def _index(self, data):
        digest = hashlib.md5(str(data).encode("utf-8")).digest()
        return int.from_bytes(digest[:8], "big") % self.capacity

    def _alt_index(self, idx, fp):
        return (idx ^ self._index(fp)) % self.capacity

    def add(self, item):
        fp = self._fingerprint(item)
        i1 = self._index(item)
        i2 = self._alt_index(i1, fp)

        if len(self.buckets[i1]) < self.bucket_size:
            self.buckets[i1].append(fp)
            return True
        if len(self.buckets[i2]) < self.bucket_size:
            self.buckets[i2].append(fp)
            return True

        idx = self._rng.choice((i1, i2))
        for _ in range(self.max_kicks):
            pos = self._rng.randrange(len(self.buckets[idx]))
            fp, self.buckets[idx][pos] = self.buckets[idx][pos], fp
            idx = self._alt_index(idx, fp)
            if len(self.buckets[idx]) < self.bucket_size:
                self.buckets[idx].append(fp)
                return True
        return False

    def __contains__(self, item):
        fp = self._fingerprint(item)
        i1 = self._index(item)
        i2 = self._alt_index(i1, fp)
        return fp in self.buckets[i1] or fp in self.buckets[i2]

    def remove(self, item):
        fp = self._fingerprint(item)
        i1 = self._index(item)
        if fp in self.buckets[i1]:
            self.buckets[i1].remove(fp)
            return True
        i2 = self._alt_index(i1, fp)
        if fp in self.buckets[i2]:
            self.buckets[i2].remove(fp)
            return True
        return False
