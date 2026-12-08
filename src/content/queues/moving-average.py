# #region resum
def moving_averages_resum(size: int, values: list[int]) -> list[float]:
    history: list[int] = []
    result = []
    for v in values:
        history.append(v)  # history grows forever
        window = history[-size:]
        result.append(sum(window) / len(window))  # re-add the whole window
    return result
# #endregion

# #region ring
def moving_averages(size: int, values: list[int]) -> list[float]:
    ring = [0] * size  # only the last `size` values
    nxt = 0  # slot to overwrite next = slot holding the oldest value
    count = 0
    total = 0
    result = []
    for v in values:
        total -= ring[nxt]  # the oldest value leaves the window (0 while filling up)
        total += v  # the new value enters
        ring[nxt] = v  # overwrite the oldest slot
        nxt = (nxt + 1) % size
        if count < size:
            count += 1
        result.append(total / count)
    return result
# #endregion
