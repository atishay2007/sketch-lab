import hashlib
import math


class HyperLogLog:
    """Minimal pure-Python HyperLogLog for distinct count estimation."""

    def __init__(self, p=8):
        if not (4 <= p <= 14):
            raise ValueError("p must be between 4 and 14")
        self.p = p
        self.m = 1 << p
        self.registers = [0] * self.m

    def _alpha(self):
        if self.m == 16:
            return 0.673
        if self.m == 32:
            return 0.697
        if self.m == 64:
            return 0.709
        return 0.7213 / (1 + 1.079 / self.m)

    def add(self, item):
        digest = hashlib.sha256(str(item).encode("utf-8")).digest()
        val = int.from_bytes(digest[:8], "big")
        idx = val >> (64 - self.p)
        rem = (val << self.p) & ((1 << 64) - 1)
        rank = 1 if rem == 0 else (64 - rem.bit_length() + 1)
        if rank > self.registers[idx]:
            self.registers[idx] = rank

    def count(self):
        denom = sum(2.0 ** -r for r in self.registers)
        raw = self._alpha() * (self.m ** 2) / denom
        if raw <= 2.5 * self.m:
            zeros = self.registers.count(0)
            if zeros > 0:
                return round(self.m * math.log(self.m / zeros))
        return round(raw)
