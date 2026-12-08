# #region copy
def rotate_copy(matrix: list[list[int]]) -> None:
    n = len(matrix)
    copy = [row[:] for row in matrix]  # O(n²) extra memory
    for r in range(n):
        for c in range(n):
            # Row r becomes column n-1-r.
            matrix[c][n - 1 - r] = copy[r][c]
# #endregion

# #region inplace
def rotate(matrix: list[list[int]]) -> None:
    n = len(matrix)
    # 1. Transpose: flip over the main diagonal (rows become columns).
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    # 2. Reverse every row.
    for row in matrix:
        row.reverse()
# #endregion
