# #region brute
def find_disappeared_brute(nums: list[int]) -> list[int]:
    missing = []
    for value in range(1, len(nums) + 1):
        if value not in nums:  # scans the whole list
            missing.append(value)
    return missing
# #endregion

# #region set
def find_disappeared_set(nums: list[int]) -> list[int]:
    present = set(nums)
    missing = []
    for value in range(1, len(nums) + 1):
        if value not in present:
            missing.append(value)
    return missing
# #endregion

# #region cyclic
def find_disappeared(nums: list[int]) -> list[int]:
    i = 0
    while i < len(nums):
        home = nums[i] - 1  # value v belongs at index v - 1
        if nums[home] != nums[i]:
            nums[i], nums[home] = nums[home], nums[i]
        else:
            i += 1  # in place, or a duplicate of what is already home
    return [j + 1 for j in range(len(nums)) if nums[j] != j + 1]
# #endregion
