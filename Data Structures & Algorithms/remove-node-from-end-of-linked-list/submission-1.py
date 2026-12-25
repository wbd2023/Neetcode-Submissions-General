# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if head is None or n <= 0:
            return head

        length = 0
        current = head
        while current is not None:
            length += 1
            current = current.next

        if n > length:
            return head

        dummy = ListNode(next=head)
        prev = dummy
        for _ in range(length - n):
            prev = prev.next

        if prev.next is not None:
            prev.next = prev.next.next

        return dummy.next
