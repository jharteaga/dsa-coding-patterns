# #region dfs
def min_depth_dfs(root: 'TreeNode | None') -> int:
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1  # @leaf
    # A missing child is not a leaf, so it must not count as depth 0.
    left = min_depth_dfs(root.left) if root.left else float('inf')  # @left
    right = min_depth_dfs(root.right) if root.right else float('inf')  # @right
    return 1 + min(left, right)  # @combine
# #endregion

# #region bfs
def min_depth(root: 'TreeNode | None') -> int:
    if root is None:
        return 0
    queue = [root]
    depth = 1  # @init
    while queue:
        nxt = []
        for node in queue:
            if node.left is None and node.right is None:
                return depth  # @leaf
            if node.left is not None:
                nxt.append(node.left)  # @children
            if node.right is not None:
                nxt.append(node.right)
        queue = nxt
        depth += 1  # @deeper
    return depth
# #endregion
