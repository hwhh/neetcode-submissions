class Solution:
    def trap(self, heights: List[int]) -> int:
        
        total = 0
        for i in range(1, len(heights) - 1): 
            max_l = max(heights[:i])
            max_r = max(heights[i + 1:])
            total += max(0, min(max_l, max_r) - heights[i])
        return total 