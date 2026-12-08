# #region linear
def search_rotated_linear(nums: list[int], target: int) -> int:
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1
# #endregion

# #region binary
def search_rotated(nums: list[int], target: int) -> int:
    lo = 0
    hi = len(nums) - 1  # @init
    while lo <= hi:
        mid = lo + (hi - lo) // 2  # @mid
        if nums[mid] == target:
            return mid  # @found

        if nums[lo] <= nums[mid]:
            # Left half [lo..mid] is sorted.  # @left-sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1  # @go-left
            else:
                lo = mid + 1  # @go-right
        else:
            # Otherwise the right half [mid..hi] must be sorted.  # @right-sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1  # @go-right2
            else:
                hi = mid - 1  # @go-left2
    return -1  # @miss
# #endregion
