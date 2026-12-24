# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None or head.next is None:
            return

        # 1. Find middle.
        slow = fast = head
        while fast.next is not None and fast.next.next is not None:
            slow, fast = slow.next, fast.next.next

        # 2. Reverse second half.
        prev, curr = None, slow.next
        slow.next = None
        while curr is not None:
            curr.next, prev, curr = prev, curr, curr.next

        # 3. Merge alternatingly.
        left, right = head, prev
        while right is not None:
            left.next, right.next, left, right = right, left.next, left.next, right.next
