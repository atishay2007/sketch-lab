import hashlib
import statistics


class CountSketch:
    """Count Sketch for unbiased frequency estimation via signed hashes."""

    def __init__(self, width=64, depth=5):
        if width <= 0 or depth <= 0:
            raise ValueError("width and depth must be positive")
        self.width = width
        self.depth = depth
        self.table = [[0] * width for _ in range(depth)]

    def _hash_pair(self, item, row):
        raw = f"{row}:{item}".encode("utf-8")
        digest = hashlib.sha256(raw).digest()
        col = int.from_bytes(digest[:8], "big") % self.width
        sign = 1 if (digest[8] & 1) == 0 else -1
        return col, sign

    def add(self, item, count=1):
        for r in range(self.depth):
            col, sign = self._hash_pair(item, r)
            self.table[r][col] += sign * count

    def estimate(self, item):
        estimates = []
        for r in range(self.depth):
            col, sign = self._hash_pair(item, r)
            estimates.append(sign * self.table[r][col])
        return int(statistics.median(estimates))
