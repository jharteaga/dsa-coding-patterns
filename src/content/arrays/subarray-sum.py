# #region brute
def subarray_sum_brute(nums: list[int], k: int) -> int:
    count = 0
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]  # sum of nums[start..end]
            if total == k:
                count += 1
    return count
# #endregion

# #region prefix
from collections import defaultdict

def subarray_sum(nums: list[int], k: int) -> int:
    # seen[s] = how many prefixes so far have sum s
    seen: defaultdict[int, int] = defaultdict(int)
    seen[0] = 1  # the empty prefix
    prefix = 0
    count = 0
    for x in nums:
        prefix += x
        # A subarray ending here sums to k exactly when an earlier
        # prefix equals (prefix - k).
        count += seen[prefix - k]
        seen[prefix] += 1
    return count
# #endregion
