# #region brute
def max_sliding_window_brute(nums: list[int], k: int) -> list[int]:
    result = []
    for start in range(len(nums) - k + 1):
        result.append(max(nums[start:start + k]))  # rescan the window
    return result
# #endregion

# #region deque
from collections import deque

def max_sliding_window(nums: list[int], k: int) -> list[int]:
    result = []
    dq: deque[int] = deque()  # indices; their values decrease from front to back
    for i, x in enumerate(nums):
        # 1. Drop the front if it has slid out of the window.
        if dq and dq[0] <= i - k:
            dq.popleft()  # @expire
        # 2. Drop smaller values from the back: they can never be the max again.
        while dq and nums[dq[-1]] <= x:
            dq.pop()  # @evict
        dq.append(i)  # @push
        # 3. The front is the maximum of the current window.
        if i >= k - 1:
            result.append(nums[dq[0]])  # @record
    return result  # @done
# #endregion
