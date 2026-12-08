# #region visited
def spiral_visited(matrix: list[list[int]]) -> list[int]:
    result = []
    if not matrix:
        return result
    rows, cols = len(matrix), len(matrix[0])
    seen = [[False] * cols for _ in range(rows)]  # a whole second matrix
    dr = [0, 1, 0, -1]  # right, down, left, up
    dc = [1, 0, -1, 0]
    r = c = d = 0
    for _ in range(rows * cols):
        result.append(matrix[r][c])
        seen[r][c] = True
        nr, nc = r + dr[d], c + dc[d]
        # Turn right when the next cell is outside the matrix or already visited.
        if nr < 0 or nr >= rows or nc < 0 or nc >= cols or seen[nr][nc]:
            d = (d + 1) % 4
        r += dr[d]
        c += dc[d]
    return result
# #endregion

# #region layers
def spiral(matrix: list[list[int]]) -> list[int]:
    result = []
    if not matrix:
        return result
    top = 0
    bottom = len(matrix) - 1
    left = 0
    right = len(matrix[0]) - 1  # @init
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            result.append(matrix[top][c])  # @right
        top += 1
        for r in range(top, bottom + 1):
            result.append(matrix[r][right])  # @down
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])  # @left
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][left])  # @up
            left += 1
    return result  # @done
# #endregion
