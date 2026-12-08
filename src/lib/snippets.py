# Small snippets shown on the primer pages (not executed).

# #region treenode
class TreeNode:
    def __init__(self, val: int):
        self.val = val
        self.left: 'TreeNode | None' = None  # root of the left subtree, or None
        self.right: 'TreeNode | None' = None  # root of the right subtree, or None

# Building   2
#           / \
#          1   3
root = TreeNode(2)
root.left = TreeNode(1)
root.right = TreeNode(3)
# #endregion

# #region traversals
def preorder(node: TreeNode | None, out: list[int]) -> None:
    if node is None:
        return
    out.append(node.val)  # node first
    preorder(node.left, out)
    preorder(node.right, out)

def inorder(node: TreeNode | None, out: list[int]) -> None:
    if node is None:
        return
    inorder(node.left, out)
    out.append(node.val)  # node in the middle
    inorder(node.right, out)

def postorder(node: TreeNode | None, out: list[int]) -> None:
    if node is None:
        return
    postorder(node.left, out)
    postorder(node.right, out)
    out.append(node.val)  # node last
# #endregion

# #region listnode
class ListNode:
    def __init__(self, val: int):
        self.val = val
        self.next: 'ListNode | None' = None  # the following node, or None at the end
# #endregion
