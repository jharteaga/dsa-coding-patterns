# #region sort
def medians_sort(values: list[int]) -> list[float]:
    seen: list[int] = []
    result = []
    for value in values:
        seen.append(value)
        ordered = sorted(seen)  # re-sort everything, every time
        mid = len(ordered) // 2
        result.append(ordered[mid] if len(ordered) % 2 == 1 else (ordered[mid - 1] + ordered[mid]) / 2)
    return result
# #endregion

# #region heaps
import heapq

def medians(values: list[int]) -> list[float]:
    low: list[int] = []  # max-heap: the smaller half, largest on top (negated: heapq is a min-heap)
    high: list[int] = []  # min-heap: the larger half, smallest on top
    result = []
    for value in values:
        # 1. Put the value in the correct half.
        if not low or value <= -low[0]:
            heapq.heappush(low, -value)  # @low
        else:
            heapq.heappush(high, value)  # @high
        # 2. Rebalance so that low has the same number of items as high, or one more.
        if len(low) > len(high) + 1:
            heapq.heappush(high, -heapq.heappop(low))  # @balance
        elif len(high) > len(low):
            heapq.heappush(low, -heapq.heappop(high))
        # 3. The median sits on top of the heaps.
        result.append(-low[0] if len(low) > len(high) else (-low[0] + high[0]) / 2)  # @median
    return result
# #endregion
