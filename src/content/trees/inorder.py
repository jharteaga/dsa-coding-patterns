# #region recursive
def inorder_recursive(root: 'TreeNode | None') -> list[int]:
    result = []

    def visit(node: 'TreeNode | None') -> None:
        if node is None:
            return  # @base
        visit(node.left)  # @left
        result.append(node.val)  # @visit
        visit(node.right)  # @right

    visit(root)
    return result  # @done
# #endregion

# #region iterative
def inorder_iterative(root: 'TreeNode | None') -> list[int]:
    result = []
    stack: list['TreeNode'] = []
    node = root
    while node is not None or stack:
        while node is not None:
            stack.append(node)  # @push
            node = node.left
        node = stack.pop()  # @pop
        result.append(node.val)  # @visit
        node = node.right  # @right
    return result  # @done
# #endregion
