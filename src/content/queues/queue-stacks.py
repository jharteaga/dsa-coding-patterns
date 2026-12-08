# #region naive
class QueueNaive:
    def __init__(self):
        self.main: list[int] = []
        self.temp: list[int] = []

    def enqueue(self, x: int) -> None:
        self.main.append(x)

    def dequeue(self) -> int:
        # The oldest item is at the bottom. Dig it out, then put everything back.
        while len(self.main) > 1:
            self.temp.append(self.main.pop())
        front = self.main.pop()
        while self.temp:
            self.main.append(self.temp.pop())
        return front

    def size(self) -> int:
        return len(self.main)
# #endregion

# #region lazy
class QueueTwoStacks:
    def __init__(self):
        self.inbox: list[int] = []  # new items are pushed here
        self.outbox: list[int] = []  # items leave from here, oldest on top

    def enqueue(self, x: int) -> None:
        self.inbox.append(x)  # @enqueue

    def dequeue(self) -> int:
        if not self.outbox:
            # Pour the inbox into the outbox. Pouring reverses the order,
            # so the oldest item ends up on top.
            while self.inbox:
                self.outbox.append(self.inbox.pop())  # @pour
        return self.outbox.pop()  # @dequeue

    def size(self) -> int:
        return len(self.inbox) + len(self.outbox)
# #endregion
