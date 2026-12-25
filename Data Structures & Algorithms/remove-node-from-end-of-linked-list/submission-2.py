# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(next=head)
        if head is None or n <= 0:
            return head

        prev = dummy
        current = dummy.next
        fast = current

        for _ in range(n):
            if fast is None:
                return dummy.next

            fast = fast.next

        while fast is not None:
            prev = current
            current = current.next
            fast = fast.next

        prev.next = current.next
        return dummy.next
