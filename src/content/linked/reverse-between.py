# #region values
def reverse_between_values(head: 'ListNode | None', left: int, right: int) -> 'ListNode | None':
    nodes = []
    node = head
    while node is not None:
        nodes.append(node)  # O(n) list
        node = node.next
    # Swap values from both ends of the segment toward the middle.
    i, j = left - 1, right - 1
    while i < j:
        nodes[i].val, nodes[j].val = nodes[j].val, nodes[i].val
        i += 1
        j -= 1
    return head
# #endregion

# #region inplace
def reverse_between(head: 'ListNode | None', left: int, right: int) -> 'ListNode | None':
    dummy = ListNode(0)  # a fake node before the head removes the "left = 1" special case
    dummy.next = head

    # 1. Walk to the node just before the segment.
    before = dummy
    for _ in range(1, left):
        before = before.next

    # 2. Reverse the segment with the standard prev / cur / next loop.
    segment_tail = before.next  # first node of the segment becomes its tail
    prev = None
    cur = before.next
    for _ in range(left, right + 1):
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    # 3. Stitch it back in: before -> (reversed segment) -> rest.
    before.next = prev
    if segment_tail is not None:
        segment_tail.next = cur
    return dummy.next
# #endregion
