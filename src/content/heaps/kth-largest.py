# #region sort
def kth_largest_sort(nums: list[int], k: int) -> int:
    ordered = sorted(nums, reverse=True)  # largest first: orders ALL n values
    return ordered[k - 1]
# #endregion

# #region heap
import heapq

def kth_largest(nums: list[int], k: int) -> int:
    # Min-heap holding the k largest values seen so far.
    # Its top is the smallest of them = the k-th largest overall.
    heap: list[int] = []
    for x in nums:
        if len(heap) < k:
            heapq.heappush(heap, x)  # still filling up  # @fill
        elif x > heap[0]:
            heapq.heapreplace(heap, x)  # x beats the weakest of the top k: swap them  # @replace
        # otherwise x is too small to matter  # @skip
    return heap[0]  # @done
# #endregion
