# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head is None:
            return None

        dummy = ListNode()
        dummy.next = head

        length = 0
        current = dummy.next

        while current is not None:
            length += 1
            current = current.next

        target = length - n + 1  # 1-based index
        if not (length >= target > 0):
            return dummy.next

        prev = dummy
        current = dummy.next

        for _ in range(target - 1):
            # print("ASD")
            prev = current
            current = current.next

        prev.next = current.next
        return dummy.next
