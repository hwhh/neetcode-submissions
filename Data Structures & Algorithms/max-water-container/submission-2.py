class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        best, lo, hi = 0, 0, len(heights) -1

        while lo < hi:
            
            top = min(heights[lo], heights[hi])
            
            best = max(best, top * (hi - lo))
            if heights[lo] < heights[hi]: 
                lo += 1
            else:
                hi -= 1
        return best