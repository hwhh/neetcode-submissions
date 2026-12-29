# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        def reverse(ll):
            prev, curr = None, ll
            while curr: 
                nxt = curr.next
                curr.next = prev
                prev, curr = curr, nxt
            return prev
        
        # l1_rev, l2_rev = reverse(l1), reverse(l2)
        curr_1, curr_2 = l1, l2
        carry, total = 0, 0 

        ll = ListNode(0)
        head = ll
        
        while curr_1 or curr_2:
            val1 = curr_1.val if curr_1 else 0
            val2 = curr_2.val if curr_2 else 0
            
            sm = val1 + val2 + carry
            ll.next = ListNode(sm % 10)
            ll = ll.next
            carry = 1 if sm > 9 else 0
                
            if curr_1: 
                curr_1 = curr_1.next
            if curr_2: 
                curr_2 = curr_2.next

        
        if carry: 
            ll.next = ListNode(1)

        
        return head.next
            

        