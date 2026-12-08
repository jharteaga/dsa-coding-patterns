# #region scan
def search_matrix_scan(matrix: list[list[int]], target: int) -> bool:
    for row in matrix:
        for value in row:
            if value == target:
                return True
    return False
# #endregion

# #region rows
def search_matrix_rows(matrix: list[list[int]], target: int) -> bool:
    # Each row is sorted, so binary search every row.
    for row in matrix:
        lo = 0
        hi = len(row) - 1
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            if row[mid] == target:
                return True
            if row[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
    return False
# #endregion

# #region stairs
def search_matrix(matrix: list[list[int]], target: int) -> bool:
    if not matrix:
        return False
    r = 0
    c = len(matrix[0]) - 1  # start at the top-right corner  # @init
    while r < len(matrix) and c >= 0:
        value = matrix[r][c]  # @look
        if value == target:
            return True  # @found
        if value > target:
            c -= 1  # everything below in this column is even bigger  # @left
        else:
            r += 1  # everything to the left in this row is even smaller  # @down
    return False  # @miss
# #endregion
