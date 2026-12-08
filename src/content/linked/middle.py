# #region count
def middle_count(head: 'ListNode | None') -> 'ListNode | None':
    # Pass 1: how long is the list?
    length = 0
    n = head
    while n is not None:
        length += 1
        n = n.next
    # Pass 2: walk to the middle.
    node = head
    for _ in range(length // 2):
        node = node.next
    return node
# #endregion

# #region fastslow
def middle(head: 'ListNode | None') -> 'ListNode | None':
    slow = head
    fast = head
    # When fast has covered the whole list, slow has covered half of it.
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow
# #endregion
