# #region scan
class LFUCacheScan:
    class Entry:
        def __init__(self, key: int, value: int, uses: int, last_used: int):
            self.key, self.value, self.uses, self.last_used = key, value, uses, last_used

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.clock = 0
        self.entries: list[LFUCacheScan.Entry] = []

    def _find(self, key: int):
        return next((e for e in self.entries if e.key == key), None)  # O(n)

    def _use(self, entry: 'LFUCacheScan.Entry') -> None:
        entry.uses += 1
        self.clock += 1
        entry.last_used = self.clock

    def get(self, key: int) -> int:
        entry = self._find(key)
        if entry is None:
            return -1
        self._use(entry)
        return entry.value

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return
        entry = self._find(key)
        if entry is not None:
            entry.value = value
            self._use(entry)
            return
        if len(self.entries) == self.capacity:
            # Scan for the fewest uses; break ties by the oldest use.
            victim = min(self.entries, key=lambda e: (e.uses, e.last_used))
            self.entries.remove(victim)
        self.clock += 1
        self.entries.append(LFUCacheScan.Entry(key, value, 1, self.clock))
# #endregion

# #region buckets
from collections import defaultdict, OrderedDict

class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.values: dict[int, int] = {}  # key -> value
        self.uses: dict[int, int] = {}  # key -> how many times it was used
        # use count -> keys with exactly that count, oldest first
        self.buckets: defaultdict[int, OrderedDict[int, None]] = defaultdict(OrderedDict)
        self.min_uses = 0  # the smallest use count present

    # Move a key from its bucket to the next one up.
    def _touch(self, key: int) -> None:
        count = self.uses[key]
        del self.buckets[count][key]
        if not self.buckets[count]:
            del self.buckets[count]
            if self.min_uses == count:
                self.min_uses += 1  # the lowest bucket just emptied
        self.uses[key] = count + 1
        self.buckets[count + 1][key] = None

    def get(self, key: int) -> int:
        if key not in self.values:
            return -1
        self._touch(key)
        return self.values[key]

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return
        if key in self.values:
            self.values[key] = value
            self._touch(key)
            return
        if len(self.values) == self.capacity:
            # Evict the oldest key of the least-used bucket.
            bucket = self.buckets[self.min_uses]
            victim, _ = bucket.popitem(last=False)
            if not bucket:
                del self.buckets[self.min_uses]
            del self.values[victim]
            del self.uses[victim]
        self.values[key] = value
        self.uses[key] = 1
        self.buckets[1][key] = None
        self.min_uses = 1  # a brand-new key always has the fewest uses
# #endregion
