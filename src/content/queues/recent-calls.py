# #region scan
def recent_counts_scan(times: list[int]) -> list[int]:
    history: list[int] = []
    result = []
    for t in times:
        history.append(t)
        # Re-count every request ever received.
        result.append(sum(1 for earlier in history if earlier >= t - 3000))
    return result
# #endregion

# #region queue
from collections import deque

def recent_counts(times: list[int]) -> list[int]:
    queue: deque[int] = deque()  # requests still inside the 3000 ms window
    result = []
    for t in times:
        queue.append(t)  # newest joins at the back
        while queue[0] < t - 3000:
            queue.popleft()  # expired ones leave from the front
        result.append(len(queue))
    return result
# #endregion
