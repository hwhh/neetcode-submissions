class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        best = 0
        for height in range(min(heights), max(heights) + 1): 
            width = 0
            for i in range(len(heights)): 
                if heights[i] >= height:
                    width += 1
                else: 
                    best = max(best, height * width)
                    width = 0
            
            best = max(best, height * width)
        return best

                