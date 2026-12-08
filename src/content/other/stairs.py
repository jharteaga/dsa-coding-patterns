# #region recursion
def climb_recursive(n: int) -> int:
    if n <= 1:
        return 1  # one way to stand still or take a single step
    # The last move was either a 1-step (from n-1) or a 2-step (from n-2).
    return climb_recursive(n - 1) + climb_recursive(n - 2)
# #endregion

# #region memo
def climb_memo(n: int, memo: dict[int, int] | None = None) -> int:
    if memo is None:
        memo = {}
    if n <= 1:
        return 1
    if n in memo:
        return memo[n]  # already solved: reuse it
    memo[n] = climb_memo(n - 1, memo) + climb_memo(n - 2, memo)
    return memo[n]
# #endregion

# #region table
def climb_table(n: int) -> int:
    ways = [0] * max(n + 1, 2)
    ways[0] = 1
    ways[1] = 1  # @base
    for step in range(2, n + 1):
        ways[step] = ways[step - 1] + ways[step - 2]  # @fill
    return ways[n]  # @done
# #endregion

# #region two
def climb(n: int) -> int:
    prev = 1  # ways to reach the step two below
    cur = 1  # ways to reach the step one below
    for _ in range(2, n + 1):
        prev, cur = cur, prev + cur  # only the last two values are ever needed
    return cur
# #endregion
