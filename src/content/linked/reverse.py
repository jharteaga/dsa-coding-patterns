# #region values
def reverse_list_values(head: 'ListNode | None') -> 'ListNode | None':
    # Copy all values out...
    values = []
    node = head
    while node is not None:
        values.append(node.val)
        node = node.next
    # ...then write them back in reverse order.
    node = head
    while node is not None:
        node.val = values.pop()
        node = node.next
    return head
# #endregion

# #region inplace
def reverse_list(head: 'ListNode | None') -> 'ListNode | None':
    prev = None
    cur = head  # @init
    while cur is not None:
        nxt = cur.next  # 1. remember the rest of the list  # @save
        cur.next = prev  # 2. turn this node's arrow around  # @flip
        prev = cur  # 3. step forward
        cur = nxt  # @step
    return prev  # the old tail is the new head  # @done
# #endregion
