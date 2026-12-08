# #region brute
def diameter_brute(root: 'TreeNode | None') -> int:
    def height(node: 'TreeNode | None') -> int:
        return 0 if node is None else 1 + max(height(node.left), height(node.right))

    if root is None:
        return 0
    # Longest path that bends at this node...
    through = height(root.left) + height(root.right)
    # ...or the longest path somewhere below it. height() is recomputed
    # from scratch for every single node.
    return max(through, diameter_brute(root.left), diameter_brute(root.right))
# #endregion

# #region onepass
def diameter(root: 'TreeNode | None') -> int:
    best = 0

    # Returns the height of `node`, and updates `best` on the way back up.
    def height(node: 'TreeNode | None') -> int:
        nonlocal best
        if node is None:
            return 0  # @null
        left = height(node.left)  # @left
        right = height(node.right)  # @right
        best = max(best, left + right)  # @update
        return 1 + max(left, right)  # @return

    height(root)
    return best  # @done
# #endregion
