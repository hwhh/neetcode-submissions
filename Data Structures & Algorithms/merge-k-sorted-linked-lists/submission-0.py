# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    
        
        heap = []
        pointers = {}
        for i in range(len(lists)):
            if lists[i]:
                heapq.heappush(heap, (lists[i].val, i)) 
                pointers[i] = lists[i]
        
        head = ListNode()
        curr = head
        while len(heap):
            (val, i) = heapq.heappop(heap)

            nxt = ListNode(val)
            curr.next = nxt 
            curr = curr.next

            if pointers[i].next: 
                pointers[i] = pointers[i].next
                heapq.heappush(heap, (pointers[i].val, i)) 
        
        return head.next

        
        


