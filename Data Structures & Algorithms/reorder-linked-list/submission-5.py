# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        # 1. Find the middle node (first middle if even length).
        slow = fast = head
        while fast.next and fast.next.next:
            slow, fast = slow.next, fast.next.next

        # 2. Split the list and reverse the second half.
        prev, curr = None, slow.next
        slow.next = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev, curr = curr, nxt

        # 3. Merge both halves alternatingly.
        left, right = head, prev
        while right:
            left_nxt, right_nxt = left.next, right.next
            left.next, right.next = right, left_nxt
            left, right = left_nxt, right_nxt
