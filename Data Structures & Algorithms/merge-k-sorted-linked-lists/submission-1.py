# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    
        
        heap = []
        # pointers = {}
        for i in range(len(lists)):
            node = lists[i]
            if node:
                heapq.heappush(heap, (node.val, i, node)) 
        
        head = ListNode()
        curr = head
        while len(heap):
            (val, i, node) = heapq.heappop(heap)

            nxt = ListNode(val)
            curr.next = nxt 
            curr = curr.next

            if node.next: 
                
                heapq.heappush(heap, (node.next.val, i, node.next)) 
        
        return head.next

        
        


