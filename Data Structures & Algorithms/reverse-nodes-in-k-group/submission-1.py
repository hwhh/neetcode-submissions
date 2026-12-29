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
                s += str(curr.val) + " -> " 
                curr = curr.next
            print(s)
                
        count = 1
        curr = head
        rtn_head = None
        prev_tail, curr_head = None, head
        
        while curr: 
            if count % k == 0:
                nxt = curr.next               # 4               ||| None
                curr.next = None              # 3 -> None       ||| 6 -> None

                new_head = reverse(curr_head) # 3 (3 -> 2 -> 1) ||| 6 -> 5 -> 4
                
                # print_ll(new_head)

                if prev_tail: 
                    prev_tail.next = new_head # 1 -> 6 ... 
                else: 
                    rtn_head = new_head
                
                prev_tail = curr_head 
                curr_head = nxt  
                curr = nxt
            else:               
                curr = curr.next

            count += 1
        
        prev_tail.next = curr_head
        
        return rtn_head
