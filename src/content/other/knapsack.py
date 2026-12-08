# #region recursion
def knapsack_recursive(weights: list[int], values: list[int], capacity: int) -> int:
    # Best value using items i, i+1, ... with `room` capacity left.
    def best(i: int, room: int) -> int:
        if i == len(weights):
            return 0
        skip = best(i + 1, room)
        if weights[i] > room:
            return skip  # does not fit
        take = values[i] + best(i + 1, room - weights[i])
        return max(skip, take)

    return best(0, capacity)
# #endregion

# #region table
def knapsack(weights: list[int], values: list[int], capacity: int) -> int:
    n = len(weights)
    # dp[i][c] = best value using only the first i items with capacity c.
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]  # @init
    for i in range(1, n + 1):
        w = weights[i - 1]
        v = values[i - 1]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]  # option 1: skip item i  # @skip
            if w <= c:
                dp[i][c] = max(dp[i][c], v + dp[i - 1][c - w])  # option 2: take it  # @take
    return dp[n][capacity]  # @done
# #endregion
