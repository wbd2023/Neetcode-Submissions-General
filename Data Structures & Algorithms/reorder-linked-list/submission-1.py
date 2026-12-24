# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None:
            return

        def getMiddle(node: ListNode) -> ListNode:
            """Return the middle node (the first middle if the length is even)."""
            slow = fast = node
            while fast.next is not None and fast.next.next is not None:
                slow = slow.next
                fast = fast.next.next
            return slow

        def reverseList(node: ListNode) -> ListNode:
            prev, curr = None, node
            while curr is not None:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev

        mid = getMiddle(head)
        left = head
        right = reverseList(mid)

        while left is not None:
            left_nxt = left.next
            left.next = right
            left = left_nxt

            right_nxt = right.next
            right.next = left
            right = right_nxt
