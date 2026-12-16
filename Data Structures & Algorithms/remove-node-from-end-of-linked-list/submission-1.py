# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 1
        left, mid, right, curr = None, None, None, head

        while curr is not None:
            if count == n:
                mid = head
                right = head.next
            elif count > n:
                left, mid = mid, right
                right = right.next

            count += 1
            curr = curr.next

        if left is not None:
            left.next = right
            return head

        return head.next
            

