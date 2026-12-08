# #region linear
def find_range_linear(nums: list[int], target: int) -> list[int]:
    first = -1
    last = -1
    for i in range(len(nums)):
        if nums[i] == target:
            if first == -1:
                first = i  # @first
            last = i  # @last
    return [first, last]  # @done
# #endregion

# #region binary
def find_range(nums: list[int], target: int) -> list[int]:
    # Index of the first element >= x (len(nums) if there is none).
    def lower_bound(x: int) -> int:
        lo = 0
        hi = len(nums)  # @init
        while lo < hi:
            mid = lo + (hi - lo) // 2  # @mid
            if nums[mid] < x:
                lo = mid + 1  # @right
            else:
                hi = mid  # @left
        return lo  # @bound

    first = lower_bound(target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]  # @miss
    last = lower_bound(target + 1) - 1  # @last
    return [first, last]  # @done
# #endregion
