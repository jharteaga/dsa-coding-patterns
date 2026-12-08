# #region sort
def kth_smallest_sort(root: 'TreeNode | None', k: int) -> int:
    values = []

    def collect(node: 'TreeNode | None') -> None:
        if node is None:
            return
        values.append(node.val)
        collect(node.left)
        collect(node.right)

    collect(root)  # every node, in no useful order
    values.sort()
    return values[k - 1]
# #endregion

# #region inorder
def kth_smallest(root: 'TreeNode | None', k: int) -> int:
    stack: list['TreeNode'] = []
    node = root
    while node is not None or stack:
        while node is not None:
            stack.append(node)  # @push
            node = node.left
        node = stack.pop()  # @pop
        k -= 1  # this is the next-smallest value
        if k == 0:
            return node.val  # @found
        node = node.right  # @right
    return -1  # k was larger than the tree
# #endregion
