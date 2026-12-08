# #region merge
def merge_sort(nums: list[int]) -> list[int]:
    def sort(lo: int, hi: int) -> None:
        if lo >= hi:
            return  # 0 or 1 element: already sorted
        mid = lo + (hi - lo) // 2  # @split
        sort(lo, mid)
        sort(mid + 1, hi)

        # Merge the two sorted halves nums[lo..mid] and nums[mid+1..hi].
        left = nums[lo:mid + 1]
        right = nums[mid + 1:hi + 1]  # @halves
        i = j = 0
        k = lo
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                nums[k] = left[i]  # @take
                i += 1
            else:
                nums[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            nums[k] = left[i]  # @rest
            i += 1
            k += 1
        while j < len(right):
            nums[k] = right[j]
            j += 1
            k += 1

    sort(0, len(nums) - 1)
    return nums  # @done
# #endregion

# #region quick
def quick_sort(nums: list[int]) -> list[int]:
    def sort(lo: int, hi: int) -> None:
        if lo >= hi:
            return
        # Use the middle element as pivot; park it at the end.
        mid = lo + (hi - lo) // 2
        nums[mid], nums[hi] = nums[hi], nums[mid]
        pivot = nums[hi]  # @pivot

        # Partition: everything smaller than the pivot goes to the left.
        store = lo
        for i in range(lo, hi):
            if nums[i] < pivot:  # @compare
                nums[i], nums[store] = nums[store], nums[i]  # @swap
                store += 1
        nums[store], nums[hi] = nums[hi], nums[store]  # pivot lands in its final place  # @place

        sort(lo, store - 1)
        sort(store + 1, hi)

    sort(0, len(nums) - 1)
    return nums  # @done
# #endregion

# #region heap
def heap_sort(nums: list[int]) -> list[int]:
    n = len(nums)

    # Push nums[i] down until both children are smaller (max-heap inside nums[0:size]).
    def sift_down(i: int, size: int) -> None:
        while True:
            l = 2 * i + 1
            r = l + 1
            largest = i
            if l < size and nums[l] > nums[largest]:
                largest = l
            if r < size and nums[r] > nums[largest]:
                largest = r
            if largest == i:
                return
            nums[i], nums[largest] = nums[largest], nums[i]
            i = largest

    # 1. Turn the array into a max-heap: O(n).
    for i in range(n // 2 - 1, -1, -1):
        sift_down(i, n)
    # 2. Repeatedly move the maximum to the end and shrink the heap.
    for end in range(n - 1, 0, -1):
        nums[0], nums[end] = nums[end], nums[0]
        sift_down(0, end)
    return nums
# #endregion

# #region counting
def counting_sort(nums: list[int]) -> list[int]:
    if not nums:
        return nums
    low, high = min(nums), max(nums)
    # One counter per possible value. No comparisons between elements at all.
    counts = [0] * (high - low + 1)
    for x in nums:
        counts[x - low] += 1

    k = 0
    for v, count in enumerate(counts):
        for _ in range(count):
            nums[k] = v + low
            k += 1
    return nums
# #endregion
