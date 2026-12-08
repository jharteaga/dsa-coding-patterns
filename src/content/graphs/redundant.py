# #region dfs
def find_redundant_dfs(edges: list[list[int]]) -> list[int]:
    neighbours: dict[int, list[int]] = {}

    # Is there already a path from `start` to `target` using the edges added so far?
    def connected(start: int, target: int) -> bool:
        seen = {start}
        stack = [start]
        while stack:
            node = stack.pop()
            if node == target:
                return True
            for nxt in neighbours.get(node, []):
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        return False

    for a, b in edges:
        if connected(a, b):
            return [a, b]  # a full graph search for every edge
        neighbours.setdefault(a, []).append(b)
        neighbours.setdefault(b, []).append(a)
    return []
# #endregion

# #region unionfind
def find_redundant(edges: list[list[int]]) -> list[int]:
    n = max(max(e) for e in edges) if edges else 0  # nodes are numbered 1..n
    parent = list(range(n + 1))  # each node is its own group
    size = [1] * (n + 1)

    # Follow parent links to the group's representative ("root").
    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path compression: skip a level on the way up
            x = parent[x]
        return x  # @find

    for a, b in edges:
        root_a = find(a)
        root_b = find(b)
        if root_a == root_b:
            return [a, b]  # already in the same group: this edge closes a cycle  # @cycle
        # Union by size: hang the smaller group under the larger one.
        if size[root_a] < size[root_b]:
            parent[root_a] = root_b  # @union
            size[root_b] += size[root_a]
        else:
            parent[root_b] = root_a
            size[root_a] += size[root_b]
    return []  # @none
# #endregion
