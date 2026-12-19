"""Pure-Python probabilistic Skip List for ordered key-value storage."""

from __future__ import annotations

import random
from typing import Any, Iterator, Optional, Tuple


class _Node:
    __slots__ = ("key", "value", "forward")

    def __init__(self, key: Any, value: Any, level: int) -> None:
        self.key = key
        self.value = value
        self.forward: list[Optional[_Node]] = [None] * (level + 1)


class SkipList:
    """Ordered map backed by a randomized multi-level linked list."""

    def __init__(
        self,
        max_level: int = 16,
        p: float = 0.5,
        seed: Optional[int] = None,
    ) -> None:
        if max_level < 1:
            raise ValueError("max_level must be >= 1")
        if not (0.0 < p < 1.0):
            raise ValueError("p must be strictly between 0 and 1")

        self.max_level = max_level
        self.p = p
        self._rng = random.Random(seed)
        self._head = _Node(None, None, max_level - 1)
        self._level = 0
        self._size = 0

    def _random_level(self) -> int:
        level = 0
        while level < self.max_level - 1 and self._rng.random() < self.p:
            level += 1
        return level

    def _find_update(self, key: Any) -> list[_Node]:
        update: list[_Node] = [self._head] * self.max_level
        current = self._head
        for i in range(self._level, -1, -1):
            while current.forward[i] is not None and current.forward[i].key < key:
                current = current.forward[i]
            update[i] = current
        return update

    def insert(self, key: Any, value: Any = True) -> None:
        """Insert a key-value pair, or overwrite the value if the key exists."""
        update = self._find_update(key)
        candidate = update[0].forward[0]

        if candidate is not None and candidate.key == key:
            candidate.value = value
            return

        new_level = self._random_level()
        if new_level > self._level:
            for i in range(self._level + 1, new_level + 1):
                update[i] = self._head
            self._level = new_level

        node = _Node(key, value, new_level)
        for i in range(new_level + 1):
            node.forward[i] = update[i].forward[i]
            update[i].forward[i] = node
        self._size += 1

    def get(self, key: Any, default: Any = None) -> Any:
        """Return the value for key if present, otherwise default."""
        current = self._head
        for i in range(self._level, -1, -1):
            while current.forward[i] is not None and current.forward[i].key < key:
                current = current.forward[i]
        candidate = current.forward[0]
        if candidate is not None and candidate.key == key:
            return candidate.value
        return default

    def delete(self, key: Any) -> bool:
        """Delete key if present. Return True if removed, False otherwise."""
        update = self._find_update(key)
        candidate = update[0].forward[0]
        if candidate is None or candidate.key != key:
            return False

        for i in range(self._level + 1):
            if update[i].forward[i] is not candidate:
                break
            update[i].forward[i] = candidate.forward[i]

        while self._level > 0 and self._head.forward[self._level] is None:
            self._level -= 1

        self._size -= 1
        return True

    def range_query(self, low: Any, high: Any) -> list[Tuple[Any, Any]]:
        """Return all (key, value) pairs with low <= key <= high in sorted order."""
        if low > high:
            return []
        current = self._head
        for i in range(self._level, -1, -1):
            while current.forward[i] is not None and current.forward[i].key < low:
                current = current.forward[i]

        results: list[Tuple[Any, Any]] = []
        node = current.forward[0]
        while node is not None and node.key <= high:
            results.append((node.key, node.value))
            node = node.forward[0]
        return results

    def __contains__(self, key: Any) -> bool:
        sentinel = object()
        return self.get(key, sentinel) is not sentinel

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[Tuple[Any, Any]]:
        node = self._head.forward[0]
        while node is not None:
            yield (node.key, node.value)
            node = node.forward[0]
