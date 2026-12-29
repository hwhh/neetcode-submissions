# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        

        def reverse(node):
            prev, curr = None, node
            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev
            
        
        def print_ll(node):
            curr = node
            s = ''
            while curr: 
                s += str(curr.val) + ', '
                curr = curr.next
            print(s)
            

        
        curr = head

        prev_tail, curr_head = None, head

        count = 1
        while curr: 
            if count % k == 0: 
                nxt = curr.next
                curr.next = None
                
                new_head = reverse(curr_head)
            
                if prev_tail:
                    prev_tail.next = new_head
                else:
                    head = new_head

                curr_head.next = nxt
                prev_tail = curr_head

                curr = nxt
                curr_head = nxt

            else: 
                curr = curr.next
            count += 1
        
        
        return head
