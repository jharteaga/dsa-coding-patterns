# #region array
import random

class RandomizedSetArray:
    def __init__(self):
        self.items: list[int] = []

    def insert(self, value: int) -> bool:
        if value in self.items:  # O(n) search
            return False
        self.items.append(value)
        return True

    def remove(self, value: int) -> bool:
        if value not in self.items:
            return False
        self.items.remove(value)  # O(n): search, then shift to close the gap
        return True

    def get_random(self) -> int:
        return random.choice(self.items)
# #endregion

# #region mapped
import random

class RandomizedSet:
    def __init__(self):
        self.items: list[int] = []  # the values, packed with no gaps -> random access by index
        self.index_of: dict[int, int] = {}  # value -> where it sits in `items`

    def insert(self, value: int) -> bool:
        if value in self.index_of:
            return False
        self.index_of[value] = len(self.items)
        self.items.append(value)
        return True

    def remove(self, value: int) -> bool:
        if value not in self.index_of:
            return False
        # Overwrite the removed slot with the LAST item, then drop the last slot.
        # Nothing shifts, so this is O(1).
        i = self.index_of[value]
        last = self.items[-1]
        self.items[i] = last
        self.index_of[last] = i
        self.items.pop()
        del self.index_of[value]
        return True

    def get_random(self) -> int:
        return random.choice(self.items)
# #endregion
