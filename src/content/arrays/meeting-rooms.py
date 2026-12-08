# #region brute
def can_attend_all_brute(meetings: list[list[int]]) -> bool:
    for i in range(len(meetings)):
        for j in range(i + 1, len(meetings)):
            a, b = meetings[i], meetings[j]
            # Two meetings clash if each one starts before the other ends.
            if a[0] < b[1] and b[0] < a[1]:
                return False
    return True
# #endregion

# #region sort
def can_attend_all(meetings: list[list[int]]) -> bool:
    ordered = sorted(meetings, key=lambda m: m[0])
    for i in range(1, len(ordered)):
        # After sorting, a clash can only be with the meeting just before.
        if ordered[i][0] < ordered[i - 1][1]:
            return False
    return True
# #endregion
