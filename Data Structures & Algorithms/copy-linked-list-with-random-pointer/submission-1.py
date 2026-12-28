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
            prev = Node(-1)
            copy, curr = prev, head
        
            mapping = {}
            while curr:
                new = Node(curr.val)
                mapping[curr] = new
                prev.next = new
                prev, curr = prev.next, curr.next
            
            curr = head
            while curr:
                node = mapping[curr]
                if curr.random:
                    node.random = mapping[curr.random]
                curr = curr.next


            return copy.next
