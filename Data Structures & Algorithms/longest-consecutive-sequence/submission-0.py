class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lookup = set(nums)
        best = 0
        while len(lookup): 
            curr, start = 0, min(lookup)
            while start in lookup: 
                lookup.remove(start)
                start, curr = start + 1, curr + 1
                best = max(best, curr)
                
        return best
