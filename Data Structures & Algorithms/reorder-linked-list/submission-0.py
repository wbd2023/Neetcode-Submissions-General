# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None:
            return None

        def getMiddle(head: ListNode) -> ListNode:
            """Return the middle node (the first middle if the length is even)."""
            slow = fast = head

            while fast.next is not None and fast.next.next is not None:
                slow = slow.next
                fast = fast.next.next

            return slow

        def reverseList(head: ListNode) -> ListNode:
            prev, curr = None, head

            while curr is not None:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            return prev

        head = head
        mid = getMiddle(head)
        tail = reverseList(mid)

        left = head
        right = tail

        while left is not None:
            nxt = left.next
            left.next = right
            left = nxt

            nxt = right.next
            right.next = left
            right = nxt

        return None
