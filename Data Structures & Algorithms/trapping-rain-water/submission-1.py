class Solution:
    def trap(self, heights: List[int]) -> int:
        max_l = [0] * len(heights)
        max_l[0] = heights[0]
        for i in range(1, len(heights)):
            max_l[i] = max(max_l[i - 1], heights[i])

        max_r = [0] * len(heights)
        max_r[-1] = heights[-1]
        for i in range(len(heights) -2, -1, -1):
            max_r[i] = max(max_r[i + 1], heights[i])


        total = 0
        for i in range(1, len(heights) - 1): 
            l, r = max_l[i - 1], max_r[i + 1]
            total += max(0, min(l, r) - heights[i])
        return total 