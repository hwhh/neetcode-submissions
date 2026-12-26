import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        p = k
        ans = [0] * (len(nums) + 1 - k)
        max_heap = [(-x, i) for (i, x) in enumerate(nums[:k])]
        heapq.heapify(max_heap)
        
        while p <= len(nums): 
            
            while max_heap[0][1] < (p - k):
                heapq.heappop(max_heap)
            
            ans[p - k] = -max_heap[0][0]
            if p < len(nums): 
                heapq.heappush(max_heap, (-nums[p], p))
            p += 1
        
        return ans

                

            
