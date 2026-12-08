# #region brute
def merge_brute(intervals: list[list[int]]) -> list[list[int]]:
    items = [list(iv) for iv in intervals]
    merged = True
    # Keep scanning all pairs until a full scan finds nothing to merge.
    while merged:
        merged = False
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                a, b = items[i], items[j]
                if a[0] <= b[1] and b[0] <= a[1]:
                    items[i] = [min(a[0], b[0]), max(a[1], b[1])]
                    items.pop(j)
                    merged = True  # the list changed: start over
                    break
            if merged:
                break
    return sorted(items, key=lambda iv: iv[0])
# #endregion

# #region sort
def merge(intervals: list[list[int]]) -> list[list[int]]:
    ordered = sorted((list(iv) for iv in intervals), key=lambda iv: iv[0])  # @sort
    result: list[list[int]] = []
    for cur in ordered:
        last = result[-1] if result else None
        if last is not None and cur[0] <= last[1]:
            last[1] = max(last[1], cur[1])  # overlaps: extend  # @extend
        else:
            result.append(cur)  # gap: start a new interval  # @new
    return result  # @done
# #endregion
