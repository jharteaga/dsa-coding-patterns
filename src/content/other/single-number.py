# #region brute
def single_number_brute(nums: list[int]) -> int:
    for i in range(len(nums)):
        count = 0
        for j in range(len(nums)):
            if nums[j] == nums[i]:
                count += 1
        if count == 1:
            return nums[i]
    return -1
# #endregion

# #region set
def single_number_set(nums: list[int]) -> int:
    unpaired = set()
    for x in nums:
        if x in unpaired:
            unpaired.remove(x)  # second sighting: its pair is complete
        else:
            unpaired.add(x)
    return next(iter(unpaired))
# #endregion

# #region xor
def single_number(nums: list[int]) -> int:
    result = 0  # @init
    for x in nums:
        result ^= x  # pairs cancel out: a ^ a = 0  # @xor
    return result  # @done
# #endregion
