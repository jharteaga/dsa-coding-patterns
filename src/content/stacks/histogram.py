# #region brute
def largest_rectangle_brute(heights: list[int]) -> int:
    best = 0
    for left in range(len(heights)):
        lowest = float('inf')
        for right in range(left, len(heights)):
            lowest = min(lowest, heights[right])  # shortest bar in [left..right]
            best = max(best, lowest * (right - left + 1))
    return best
# #endregion

# #region stack
def largest_rectangle(heights: list[int]) -> int:
    best = 0
    stack: list[int] = []  # indices of bars with increasing heights
    for i in range(len(heights) + 1):
        h = 0 if i == len(heights) else heights[i]  # a final 0 flushes the stack
        # A shorter bar ends every taller bar's rectangle.
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            # The rectangle spans from just after the previous shorter bar up to i - 1.
            left_edge = 0 if not stack else stack[-1] + 1
            best = max(best, height * (i - left_edge))
        stack.append(i)
    return best
# #endregion
