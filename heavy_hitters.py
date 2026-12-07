class MisraGries:
    """Frequent-items streaming summary using the Misra-Gries algorithm."""

    def __init__(self, k=5):
        if k < 2:
            raise ValueError("k must be at least 2")
        self.k = k
        self.counters = {}

    def add(self, item):
        if item in self.counters:
            self.counters[item] += 1
        elif len(self.counters) < self.k - 1:
            self.counters[item] = 1
        else:
            to_delete = []
            for key in self.counters:
                self.counters[key] -= 1
                if self.counters[key] == 0:
                    to_delete.append(key)
            for key in to_delete:
                del self.counters[key]

    def top_items(self):
        return sorted(self.counters.items(), key=lambda x: x[1], reverse=True)
