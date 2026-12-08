# #region brute
def missing_number_brute(nums: list[int]) -> int:
    for value in range(len(nums) + 1):
        if value not in nums:  # `in` scans the whole list
            return value
    return -1
# #endregion

# #region cyclic
def missing_number(nums: list[int]) -> int:
    n = len(nums)
    i = 0
    while i < n:
        home = nums[i]  # value v belongs at index v  # @look
        if home < n and nums[home] != nums[i]:
            nums[i], nums[home] = nums[home], nums[i]  # send it home  # @swap
        else:
            i += 1  # already home (or it is n, which has no slot)  # @next
    for j in range(n):
        if nums[j] != j:
            return j  # @scan
    return n  # @all
# #endregion
