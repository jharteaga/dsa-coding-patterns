# #region relabel
def count_components_relabel(n: int, edges: list[list[int]]) -> int:
    label = list(range(n))  # every node starts in its own group
    changed = True
    # Sweep over all edges, copying the smaller label across, until nothing changes.
    while changed:
        changed = False
        for a, b in edges:
            if label[a] != label[b]:
                low = min(label[a], label[b])
                label[a] = low
                label[b] = low
                changed = True
    return len(set(label))
# #endregion

# #region dfs
def count_components(n: int, edges: list[list[int]]) -> int:
    # 1. Adjacency list: for every node, the list of its neighbours.
    neighbours: list[list[int]] = [[] for _ in range(n)]
    for a, b in edges:
        neighbours[a].append(b)
        neighbours[b].append(a)  # undirected: record both directions

    # 2. Start a search from every node not reached by an earlier search.
    seen = [False] * n
    components = 0
    for start in range(n):
        if seen[start]:
            continue  # @skip
        components += 1  # @new
        stack = [start]
        seen[start] = True
        while stack:
            node = stack.pop()  # @visit
            for nxt in neighbours[node]:
                if not seen[nxt]:
                    seen[nxt] = True  # @mark
                    stack.append(nxt)
    return components  # @done
# #endregion
