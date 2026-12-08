# #region brute
def level_order_brute(root: 'TreeNode | None') -> list[list[int]]:
    def height(node: 'TreeNode | None') -> int:
        return 0 if node is None else 1 + max(height(node.left), height(node.right))

    # Walk down from the root and collect only the nodes at `depth`.
    def collect(node: 'TreeNode | None', depth: int, result: list[int]) -> None:
        if node is None:
            return
        if depth == 0:
            result.append(node.val)  # @collect
        else:
            collect(node.left, depth - 1, result)  # @descend
            collect(node.right, depth - 1, result)

    levels = []
    for depth in range(height(root)):
        level: list[int] = []
        collect(root, depth, level)  # one full walk from the root per level  # @level
        levels.append(level)
    return levels  # @done
# #endregion

# #region bfs
def level_order(root: 'TreeNode | None') -> list[list[int]]:
    levels = []
    if root is None:
        return levels
    queue = [root]  # @init
    while queue:
        level = []
        nxt = []  # @level
        for node in queue:
            level.append(node.val)  # @visit
            if node.left is not None:
                nxt.append(node.left)  # @children
            if node.right is not None:
                nxt.append(node.right)
        levels.append(level)  # @push
        queue = nxt
    return levels  # @done
# #endregion
