class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, suffix = [0] * len(nums), [0] * len(nums)
        prefix[0], suffix[-1] = nums[0], nums[-1]
        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] * nums[i]
        for i in range(len(nums) - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i]

        output = [0] * len(nums)
        for i in range(len(nums)):
            pre = 1 if i == 0 else prefix[i - 1]
            suf = 1 if i == len(nums) - 1 else suffix[i + 1]
            output[i] = pre * suf

        return output
