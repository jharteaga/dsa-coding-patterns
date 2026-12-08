# #region scan
def search_flat_scan(matrix: list[list[int]], target: int) -> bool:
    for row in matrix:
        if target in row:
            return True
    return False
# #endregion

# #region binary
def search_flat(matrix: list[list[int]], target: int) -> bool:
    if not matrix:
        return False
    cols = len(matrix[0])
    # Pretend the matrix is one long sorted array of rows * cols elements.
    lo = 0
    hi = len(matrix) * cols - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        value = matrix[mid // cols][mid % cols]  # index -> (row, col)
        if value == target:
            return True
        if value < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False
# #endregion
