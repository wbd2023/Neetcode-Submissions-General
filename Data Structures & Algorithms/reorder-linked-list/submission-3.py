# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None or head.next is None:
            return

        def getMiddle(node: ListNode) -> ListNode:
            slow = fast = node
            while fast.next is not None and fast.next.next is not None:
                slow = slow.next
                fast = fast.next.next
            return slow

        def reverseList(node: Optional[ListNode]) -> Optional[ListNode]:
            prev, curr = None, node
            while curr is not None:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev

        # 1. Split into two halves and reverse the second half.
        mid = getMiddle(head)
        right = reverseList(mid.next)
        mid.next = None
        left = head

        # 2. Merge alternatingly (right is equal in length or one node shorter).
        while right is not None:
            left_nxt, right_nxt = left.next, right.next
            left.next = right
            right.next = left_nxt
            left, right = left_nxt, right_nxt
