class Solution:


    def longestConsecutive(self, nums: List[int]) -> int:
        if not len(nums):
            return 0
        vals = set(nums)        
        best = 0
        while vals:
            
            curr = vals.pop()
            lo, hi, count = curr - 1, curr + 1, 1
            while lo in vals: 
                vals.remove(lo)
                lo -= 1
                count += 1

            while hi in vals: 
                vals.remove(hi)
                hi += 1
                count += 1

            best = max(best, count)   

        return best




        