# #region brute
def sorted_squares_brute(nums: list[int]) -> list[int]:
    # Squaring breaks the order (negatives become large), so sort again.
    return sorted(x * x for x in nums)
# #endregion

# #region two
def sorted_squares(nums: list[int]) -> list[int]:
    result = [0] * len(nums)
    left, right = 0, len(nums) - 1
    # The largest square is always at one of the two ends. Fill `result` from the back.
    for k in range(len(nums) - 1, -1, -1):
        if abs(nums[left]) > abs(nums[right]):
            result[k] = nums[left] * nums[left]
            left += 1
        else:
            result[k] = nums[right] * nums[right]
            right -= 1
    return result
# #endregion
