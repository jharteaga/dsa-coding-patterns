# #region brute
def two_sum_brute(nums: list[int], target: int) -> list[int]:
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return [-1, -1]
# #endregion

# #region map
def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}  # value -> index where we saw it
    for j, x in enumerate(nums):
        need = target - x  # @need
        if need in seen:
            return [seen[need], j]  # @found
        seen[x] = j  # @store
    return [-1, -1]  # @miss
# #endregion
