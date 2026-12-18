class Solution:
    def canJump(self, nums: List[int]) -> bool:
        if nums[0] == 0:
            return len(nums) == 1

        futhest = 0
        for i in range(len(nums)): 
            if futhest >= len(nums) - 1: 
                return True
            
            if futhest < i: 
                return False
            
            futhest = max(futhest, i + nums[i])
        
        return True