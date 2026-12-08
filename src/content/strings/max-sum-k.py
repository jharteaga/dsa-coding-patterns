# #region brute
def max_sum_brute(nums: list[int], k: int) -> int:
    best = float('-inf')
    for start in range(len(nums) - k + 1):
        total = 0
        for i in range(start, start + k):
            total += nums[i]  # re-add all k elements  # @add
        best = max(best, total)  # @best
    return best  # @done
# #endregion

# #region window
def max_sum(nums: list[int], k: int) -> int:
    total = sum(nums[:k])  # first window  # @first
    best = total
    for right in range(k, len(nums)):
        total += nums[right]  # one element enters on the right...  # @enter
        total -= nums[right - k]  # ...one leaves on the left  # @leave
        best = max(best, total)  # @best
    return best  # @done
# #endregion
