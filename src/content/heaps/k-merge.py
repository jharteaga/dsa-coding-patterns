# #region concat
def merge_k_sort(lists: list[list[int]]) -> list[int]:
    # Glue everything together and sort from scratch,
    # ignoring that every list was already sorted.
    return sorted(x for lst in lists for x in lst)
# #endregion

# #region heap
import heapq

def merge_k(lists: list[list[int]]) -> list[int]:
    # Heap entries: (value, which list, index inside that list). heapq is a min-heap.
    heap = [(lst[0], li, 0) for li, lst in enumerate(lists) if lst]  # the head of every list  # @seed
    heapq.heapify(heap)

    result = []
    while heap:
        value, li, i = heapq.heappop(heap)  # smallest of all the heads  # @pop
        result.append(value)
        if i + 1 < len(lists[li]):
            heapq.heappush(heap, (lists[li][i + 1], li, i + 1))  # its successor steps up  # @push
    return result  # @done
# #endregion
