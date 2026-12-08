# #region brute
def is_valid_bst_brute(root: 'TreeNode | None') -> bool:
    def max_of(node: 'TreeNode | None') -> float:
        return float('-inf') if node is None else max(node.val, max_of(node.left), max_of(node.right))

    def min_of(node: 'TreeNode | None') -> float:
        return float('inf') if node is None else min(node.val, min_of(node.left), min_of(node.right))

    if root is None:
        return True
    # Scan the whole left and right subtrees of this node...
    if max_of(root.left) >= root.val or min_of(root.right) <= root.val:
        return False
    # ...then repeat the same scans for every node below.
    return is_valid_bst_brute(root.left) and is_valid_bst_brute(root.right)
# #endregion

# #region bounds
def is_valid_bst(root: 'TreeNode | None', low: float = float('-inf'), high: float = float('inf')) -> bool:
    if root is None:
        return True  # @null
    if root.val <= low or root.val >= high:
        return False  # @check
    return (
        is_valid_bst(root.left, low, root.val) and  # @left
        is_valid_bst(root.right, root.val, high)  # @right
    )
# #endregion
