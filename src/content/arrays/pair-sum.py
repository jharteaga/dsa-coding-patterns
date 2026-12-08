# #region brute
def pair_sum_brute(nums: list[int], target: int) -> list[int]:
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:  # @check
                return [i, j]
    return [-1, -1]  # @miss
# #endregion

# #region two
def pair_sum(nums: list[int], target: int) -> list[int]:
    left = 0
    right = len(nums) - 1  # @init
    while left < right:
        total = nums[left] + nums[right]  # @sum
        if total == target:
            return [left, right]  # @found
        if total < target:
            left += 1  # need a bigger sum  # @left
        else:
            right -= 1  # need a smaller sum  # @right
    return [-1, -1]  # @miss
# #endregion
