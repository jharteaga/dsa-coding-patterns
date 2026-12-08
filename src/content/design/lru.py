# #region scan
class LRUCacheScan:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.entries: list[tuple[int, int]] = []  # (key, value), least recently used first

    def _index(self, key: int) -> int:
        return next((i for i, (k, _) in enumerate(self.entries) if k == key), -1)  # O(n) search

    def get(self, key: int) -> int:
        i = self._index(key)
        if i == -1:
            return -1
        entry = self.entries.pop(i)  # O(n) removal
        self.entries.append(entry)  # most recently used goes to the end
        return entry[1]

    def put(self, key: int, value: int) -> None:
        i = self._index(key)
        if i != -1:
            self.entries.pop(i)
        elif len(self.entries) == self.capacity:
            self.entries.pop(0)  # evict the oldest: O(n)
        self.entries.append((key, value))
# #endregion

# #region dll
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        # OrderedDict = a hash map plus a doubly linked list, so lookup, move and
        # removal at either end are all O(1). First = least recently used, last = most.
        self.cache: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1  # @miss
        self.cache.move_to_end(key)  # using it makes it the most recent  # @touch
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key] = value  # @update
            self.cache.move_to_end(key)
            return
        if len(self.cache) == self.capacity:
            self.cache.popitem(last=False)  # drop the least recently used  # @evict
        self.cache[key] = value  # @insert
# #endregion
