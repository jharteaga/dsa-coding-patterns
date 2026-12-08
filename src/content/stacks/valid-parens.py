# #region brute
def is_valid_brute(s: str) -> bool:
    # Keep deleting adjacent matching pairs until none are left.
    prev = None
    while s != prev:
        prev = s
        s = s.replace('()', '').replace('[]', '').replace('{}', '')  # each pass is O(n)
    return len(s) == 0
# #endregion

# #region stack
def is_valid(s: str) -> bool:
    closes = {')': '(', ']': '[', '}': '{'}
    stack: list[str] = []
    for ch in s:
        if ch in '([{':
            stack.append(ch)  # @push
        else:
            # A closer must match the most recent unclosed opener.
            if not stack or stack.pop() != closes[ch]:
                return False  # @pop
    return not stack  # @end
# #endregion
