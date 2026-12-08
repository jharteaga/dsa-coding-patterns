# #region set
def has_cycle_set(head: 'ListNode | None') -> bool:
    seen = set()  # remembers every node visited
    node = head
    while node is not None:
        if node in seen:
            return True  # been here before: we are going in circles
        seen.add(node)
        node = node.next
    return False  # reached the end
# #endregion

# #region floyd
def has_cycle(head: 'ListNode | None') -> bool:
    slow = head
    fast = head  # @init
    while fast is not None and fast.next is not None:
        slow = slow.next  # 1 step  # @move
        fast = fast.next.next  # 2 steps
        if slow is fast:
            return True  # fast caught up from behind  # @meet
    return False  # fast fell off the end: no cycle  # @end
# #endregion
