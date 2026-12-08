# #region bubble
def bubble_sort(nums: list[int]) -> list[int]:
    n = len(nums)
    for p in range(n - 1):
        swapped = False
        # After each pass the largest remaining value has "bubbled" to the end.
        for j in range(n - 1 - p):
            if nums[j] > nums[j + 1]:  # @compare
                nums[j], nums[j + 1] = nums[j + 1], nums[j]  # @swap
                swapped = True
        if not swapped:
            break  # no swaps = already sorted  # @early
    return nums  # @done
# #endregion

# #region selection
def selection_sort(nums: list[int]) -> list[int]:
    n = len(nums)
    for i in range(n - 1):
        smallest = i  # @start
        for j in range(i + 1, n):
            if nums[j] < nums[smallest]:
                smallest = j  # @compare
        if smallest != i:
            nums[i], nums[smallest] = nums[smallest], nums[i]  # @swap
    return nums  # @done
# #endregion

# #region insertion
def insertion_sort(nums: list[int]) -> list[int]:
    for i in range(1, len(nums)):
        value = nums[i]  # @pick
        j = i - 1
        # Shift larger values one slot right to open a gap.
        while j >= 0 and nums[j] > value:
            nums[j + 1] = nums[j]  # @shift
            j -= 1
        nums[j + 1] = value  # @insert
    return nums  # @done
# #endregion
