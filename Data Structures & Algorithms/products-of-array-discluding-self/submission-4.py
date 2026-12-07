class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prefix, postfix = nums[::], nums[::]
        for i in range(1, len(nums)):
            prefix[i] *= prefix[i - 1]
        
        for i in range(len(nums) - 2, -1 , -1):
            postfix[i] *= postfix[i + 1]

        ans = [0] * len(nums)
        ans[0], ans[-1] = postfix[1], prefix[-2]

        for i in range(1, len(nums) - 1): 
            ans[i] = prefix[i - 1] * postfix[i + 1]
        
        return ans