# #region brute
def max_profit_brute(prices: list[int]) -> int:
    best = 0
    for buy in range(len(prices)):
        for sell in range(buy + 1, len(prices)):
            best = max(best, prices[sell] - prices[buy])
    return best
# #endregion

# #region onepass
def max_profit(prices: list[int]) -> int:
    cheapest = float('inf')  # lowest price seen so far = best day to have bought
    best = 0
    for price in prices:
        cheapest = min(cheapest, price)
        best = max(best, price - cheapest)  # sell today
    return best
# #endregion
