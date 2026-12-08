# #region relabel
def num_islands_relabel(grid: list[list[int]]) -> int:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    # Give every land cell its own label...
    label = [[r * cols + c if grid[r][c] == 1 else -1 for c in range(cols)] for r in range(rows)]

    # ...then let each cell copy the smallest label among its neighbours,
    # sweeping the whole grid again and again until nothing changes.
    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if label[r][c] == -1:
                    continue
                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= rows or nc < 0 or nc >= cols or label[nr][nc] == -1:
                        continue
                    if label[nr][nc] < label[r][c]:
                        label[r][c] = label[nr][nc]
                        changed = True
    return len({x for row in label for x in row if x != -1})
# #endregion

# #region flood
def num_islands(grid: list[list[int]]) -> int:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    seen = [[False] * cols for _ in range(rows)]
    islands = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1 or seen[r][c]:
                continue  # @scan
            islands += 1  # unvisited land = a brand-new island  # @new
            # Flood fill: mark every cell reachable from here.
            stack = [(r, c)]
            seen[r][c] = True
            while stack:
                cr, cc = stack.pop()  # @pop
                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    nr, nc = cr + dr, cc + dc
                    if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                        continue
                    if grid[nr][nc] != 1 or seen[nr][nc]:
                        continue
                    seen[nr][nc] = True  # @mark
                    stack.append((nr, nc))
    return islands  # @done
# #endregion
