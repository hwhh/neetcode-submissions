class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        l, r = 0, len(nums) - 1

        while l < r: 
            while nums[l] + nums[r] > target: 
                r -= 1
            while nums[l] + nums[r] < target:
                l += 1

            if  nums[r] + nums[l] == target: 
                return [l + 1, r + 1]
        return []