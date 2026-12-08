# #region cascade
def subsets_cascade(nums: list[int]) -> list[list[int]]:
    result = [[]]  # start with just the empty subset
    for x in nums:
        # Every existing subset spawns a copy that also contains x.
        result += [subset + [x] for subset in result]
    return result
# #endregion

# #region backtrack
def subsets(nums: list[int]) -> list[list[int]]:
    result = []
    current = []

    # Decide, for nums[i], nums[i+1], ...: is it in the subset or not?
    def decide(i: int) -> None:
        if i == len(nums):
            result.append(current[:])  # every decision made: record a copy  # @record
            return
        current.append(nums[i])  # choice 1: include nums[i]  # @include
        decide(i + 1)
        current.pop()  # undo the choice (backtrack)...  # @undo
        decide(i + 1)  # ...choice 2: exclude nums[i]  # @exclude

    decide(0)
    return result  # @done
# #endregion
