# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    # [0, n-1, 1, n-2, 2, n-3, ...]

    def reorderList(self, head: Optional[ListNode]) -> None:
        
        indexes = {}
        i = 0 
        curr = head
        while curr:
            indexes[i] = curr
            curr = curr.next
            i += 1
        
        j = 1
        curr = head
        while j < i:
            if j % 2 == 0:
                curr.next = indexes[j // 2]
            else:
                curr.next = indexes[i - 1 - j // 2]
            
            curr = curr.next
            j += 1

        curr.next = None


