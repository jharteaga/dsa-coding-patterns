# #region brute
def max_subarray_brute(nums: list[int]) -> int:
    best = float('-inf')
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            best = max(best, total)
    return best
# #endregion

# #region kadane
def max_subarray(nums: list[int]) -> int:
    current = nums[0]  # best sum of a subarray ending exactly here
    best = nums[0]  # @init
    for i in range(1, len(nums)):
        # Extend the previous run, or start fresh at nums[i]?
        current = max(nums[i], current + nums[i])  # @choose
        best = max(best, current)  # @best
    return best  # @done
# #endregion
