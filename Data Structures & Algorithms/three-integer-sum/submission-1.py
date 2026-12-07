class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        result = set()
        for i in range(len(nums) - 2):
            target = (-1 * nums[i])
            start, end = i + 1, len(nums) - 1
            while start < end: 
                if nums[start] + nums[end] < target: 
                    start += 1
                elif  nums[start] + nums[end] > target:
                    end -= 1
                else: 
                    result.add((nums[i], nums[start], nums[end]))
                    start += 1

                
        return list(map(lambda x: [x[0], x[1], x[2]], result))
