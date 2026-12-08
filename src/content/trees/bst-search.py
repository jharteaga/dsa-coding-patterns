# #region dfs
def contains_dfs(root: 'TreeNode | None', target: int) -> bool:
    if root is None:
        return False
    if root.val == target:
        return True  # @check
    # Ignores the ordering: looks in both subtrees.
    return contains_dfs(root.left, target) or contains_dfs(root.right, target)  # @both
# #endregion

# #region bst
def contains(root: 'TreeNode | None', target: int) -> bool:
    node = root  # @init
    while node is not None:
        if target == node.val:
            return True  # @found
        node = node.left if target < node.val else node.right  # @step
    return False  # @miss
# #endregion
