# #region heap
# Python ships with a binary min-heap: the heapq module, which works on a plain list.
# The smallest item is always at index 0.
import heapq

min_heap: list[int] = []
heapq.heappush(min_heap, 5)         # add                  O(log n)
smallest = min_heap[0]              # look at the top      O(1)
smallest = heapq.heappop(min_heap)  # remove the top       O(log n)
size = len(min_heap)

# Max-heap: push negated values (or negated priorities) and negate again on the way out.
max_heap: list[int] = []
heapq.heappush(max_heap, -5)
largest = -heapq.heappop(max_heap)

# Items with a priority: push tuples, they compare element by element.
tasks: list[tuple[int, str]] = []
heapq.heappush(tasks, (3, 'task'))
# #endregion
