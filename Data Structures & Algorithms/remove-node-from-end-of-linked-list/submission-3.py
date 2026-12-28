# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        i = 0
        prev, curr, foward = None, head, head
        while foward: 
            foward = foward.next
            if i >= n:
                prev, curr = curr, curr.next    
            i += 1

        if not prev: 
            return head.next

        prev.next = curr.next
        
        return head

