# #region shift
class ShiftQueue:
    def __init__(self, capacity: int):
        self.items = [0] * capacity
        self.count = 0

    def enqueue(self, x: int) -> bool:
        if self.count == len(self.items):
            return False  # full
        self.items[self.count] = x
        self.count += 1
        return True

    def dequeue(self) -> bool:
        if self.count == 0:
            return False  # empty
        # The front is always index 0, so everyone else shuffles forward.
        # (This is what list.pop(0) does internally.)
        for i in range(1, self.count):
            self.items[i - 1] = self.items[i]
        self.count -= 1
        return True

    def front(self) -> int:
        return -1 if self.count == 0 else self.items[0]

    def rear(self) -> int:
        return -1 if self.count == 0 else self.items[self.count - 1]
# #endregion

# #region ring
class RingBuffer:
    def __init__(self, capacity: int):
        self.slots = [0] * capacity
        self.head = 0  # index of the oldest item
        self.count = 0  # how many items are stored

    def enqueue(self, x: int) -> bool:
        if self.count == len(self.slots):
            return False  # full  # @full
        tail = (self.head + self.count) % len(self.slots)  # wraps around
        self.slots[tail] = x  # @enqueue
        self.count += 1
        return True

    def dequeue(self) -> bool:
        if self.count == 0:
            return False  # empty  # @empty
        self.head = (self.head + 1) % len(self.slots)  # nothing moves: only the index  # @dequeue
        self.count -= 1
        return True

    def front(self) -> int:
        return -1 if self.count == 0 else self.slots[self.head]

    def rear(self) -> int:
        return -1 if self.count == 0 else self.slots[(self.head + self.count - 1) % len(self.slots)]
# #endregion
