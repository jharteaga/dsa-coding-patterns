# #region linear
def linear_search(nums: list[int], target: int) -> int:
    for i in range(len(nums)):
        if nums[i] == target:
            return i  # @check
    return -1  # @miss
# #endregion

# #region binary
def binary_search(nums: list[int], target: int) -> int:
    lo = 0
    hi = len(nums) - 1  # @init
    while lo <= hi:
        mid = lo + (hi - lo) // 2  # @mid
        if nums[mid] == target:
            return mid  # @found
        if nums[mid] < target:
            lo = mid + 1  # @right
        else:
            hi = mid - 1  # @left
    return -1  # @miss
# #endregion
