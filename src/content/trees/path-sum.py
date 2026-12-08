# #region brute
def has_path_sum_brute(root: 'TreeNode | None', target: int) -> bool:
    # 1. Collect every root-to-leaf path as its own list.
    paths: list[list[int]] = []

    def collect(node: 'TreeNode | None', path: list[int]) -> None:
        if node is None:
            return
        nxt = path + [node.val]  # copies the whole path: O(h)
        if node.left is None and node.right is None:
            paths.append(nxt)
        collect(node.left, nxt)
        collect(node.right, nxt)

    collect(root, [])

    # 2. Add up each path and compare.
    return any(sum(path) == target for path in paths)
# #endregion

# #region dfs
def has_path_sum(root: 'TreeNode | None', target: int) -> bool:
    if root is None:
        return False  # @null
    remaining = target - root.val  # @enter
    if root.left is None and root.right is None:
        return remaining == 0  # @leaf
    return has_path_sum(root.left, remaining) or has_path_sum(root.right, remaining)  # @recurse
# #endregion
