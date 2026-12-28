"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
            

            curr = head
            while curr: 
                old = curr.next
                curr.next = Node(curr.val)
                curr = curr.next
                curr.next = old
                curr = curr.next

            curr = head
            while curr:                 
                curr.next.random = curr.random.next if curr.random else None
                curr = curr.next.next
            

            dummy = Node(-1)
            copy, curr = dummy, head             
            while curr: 
                dummy.next = curr.next
                dummy = dummy.next
                curr = curr.next.next
            
            
            return copy.next
