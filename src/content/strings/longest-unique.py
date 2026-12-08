# #region brute
def longest_unique_brute(s: str) -> int:
    best = 0
    for start in range(len(s)):
        seen = set()
        # Extend from `start` until a character repeats.
        for end in range(start, len(s)):
            if s[end] in seen:
                break
            seen.add(s[end])
            best = max(best, end - start + 1)
    return best
# #endregion

# #region window
def longest_unique(s: str) -> int:
    last_seen: dict[str, int] = {}  # character -> its most recent index
    left = 0  # window is s[left..right], always free of repeats
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1  # jump past the earlier copy of ch  # @shrink
        last_seen[ch] = right  # @grow
        best = max(best, right - left + 1)  # @best
    return best  # @done
# #endregion
