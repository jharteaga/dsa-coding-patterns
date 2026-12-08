# #region scan
class MinStackScan:
    def __init__(self):
        self.items: list[int] = []

    def push(self, x: int) -> None:
        self.items.append(x)

    def pop(self) -> None:
        self.items.pop()

    def top(self) -> int:
        return self.items[-1]

    def get_min(self) -> int:
        return min(self.items)  # looks at every element, every time
# #endregion

# #region mins
class MinStack:
    def __init__(self):
        self.items: list[int] = []
        self.mins: list[int] = []  # top = smallest value currently in `items`

    def push(self, x: int) -> None:
        self.items.append(x)
        current_min = x if not self.mins else min(x, self.mins[-1])
        self.mins.append(current_min)

    def pop(self) -> None:
        self.items.pop()
        self.mins.pop()  # the minimum "rewinds" automatically

    def top(self) -> int:
        return self.items[-1]

    def get_min(self) -> int:
        return self.mins[-1]
# #endregion
