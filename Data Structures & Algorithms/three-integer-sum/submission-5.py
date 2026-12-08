class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            t = -nums[i]
            lo, hi = i + 1, len(nums) - 1

            while lo < hi:
                curr = nums[lo] + nums[hi]
                if curr > t: 
                    hi -= 1
                elif curr < t: 
                    lo += 1
                else:
                    ans.append([nums[i], nums[lo], nums[hi]])
                    lo += 1
                    hi -= 1

                    while hi > lo and nums[hi] == nums[hi + 1]:
                        hi -= 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1




        return ans






