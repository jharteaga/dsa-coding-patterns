# #region dfs
def shortest_path_dfs(grid: list[list[int]]) -> int:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    if rows == 0 or grid[0][0] == 1:
        return -1
    on_path = [[False] * cols for _ in range(rows)]
    best = float('inf')

    # Try every possible route and remember the shortest.
    def walk(r: int, c: int, steps: int) -> None:
        nonlocal best
        if r == rows - 1 and c == cols - 1:
            best = min(best, steps)
            return
        on_path[r][c] = True
        for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nr, nc = r + dr, c + dc
            if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                continue
            if grid[nr][nc] == 1 or on_path[nr][nc]:
                continue
            walk(nr, nc, steps + 1)
        on_path[r][c] = False  # un-mark, so other routes may pass through here

    walk(0, 0, 0)
    return -1 if best == float('inf') else best
# #endregion

# #region bfs
def shortest_path(grid: list[list[int]]) -> int:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    if rows == 0 or grid[0][0] == 1:
        return -1
    seen = [[False] * cols for _ in range(rows)]
    seen[0][0] = True
    frontier = [(0, 0)]  # all cells exactly `steps` moves from the start
    steps = 0
    while frontier:
        nxt = []
        for r, c in frontier:
            if r == rows - 1 and c == cols - 1:
                return steps  # first arrival = shortest
            for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                nr, nc = r + dr, c + dc
                if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                    continue
                if grid[nr][nc] == 1 or seen[nr][nc]:
                    continue
                seen[nr][nc] = True  # marked for good: we already have the shortest way here
                nxt.append((nr, nc))
        frontier = nxt
        steps += 1
    return -1
# #endregion
