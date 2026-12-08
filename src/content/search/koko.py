# #region linear
def min_speed_linear(piles: list[int], h: int) -> int:
    def hours_at(speed: int) -> int:
        return sum((pile + speed - 1) // speed for pile in piles)  # ceil(pile / speed)

    # Try every speed, slowest first. The first one that is fast enough wins.
    speed = 1
    while hours_at(speed) > h:
        speed += 1
    return speed
# #endregion

# #region binary
def min_speed(piles: list[int], h: int) -> int:
    def hours_at(speed: int) -> int:
        return sum((pile + speed - 1) // speed for pile in piles)  # ceil(pile / speed)

    lo = 1  # slowest speed worth trying
    hi = max(piles)  # always fast enough: one pile per hour  # @init
    while lo < hi:
        mid = lo + (hi - lo) // 2  # @mid
        if hours_at(mid) <= h:
            hi = mid  # @ok
        else:
            lo = mid + 1  # @slow
    return lo  # @done
# #endregion
