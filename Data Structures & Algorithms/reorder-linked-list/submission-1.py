# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        # slow is mid_point, fast is end
        prev, curr = None, slow.next
        slow.next = None
        
        while curr: 
            nxt = curr.next
            curr.next = prev
            prev, curr = curr, nxt


        l1, l2 = head.next, prev
        i = 1
        curr = head
        
        while l1 and l2:
            if i % 2 == 0:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next

            curr = curr.next
            i += 1

        curr.next = l1 or l2
        





            


        
       


