# #region brute
def generate_parens_brute(n: int) -> list[str]:
    def is_valid(s: str) -> bool:
        open_count = 0
        for ch in s:
            open_count += 1 if ch == '(' else -1
            if open_count < 0:
                return False  # closed something that was never opened
        return open_count == 0

    result = []

    # Build EVERY string of length 2n over "(" and ")" — 2^(2n) of them — then filter.
    def build(s: str) -> None:
        if len(s) == 2 * n:
            if is_valid(s):
                result.append(s)
            return
        build(s + '(')
        build(s + ')')

    build('')
    return result
# #endregion

# #region backtrack
def generate_parens(n: int) -> list[str]:
    result = []

    # `open_count` and `close_count` = how many of each bracket are already in s.
    def build(s: str, open_count: int, close_count: int) -> None:
        if len(s) == 2 * n:
            result.append(s)  # only valid strings can ever get here
            return
        if open_count < n:
            build(s + '(', open_count + 1, close_count)  # may open while some remain
        if close_count < open_count:
            build(s + ')', open_count, close_count + 1)  # may close only what is open

    build('', 0, 0)
    return result
# #endregion
