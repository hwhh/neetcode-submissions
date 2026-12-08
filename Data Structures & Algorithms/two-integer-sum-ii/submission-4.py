class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            pos = self.binSearch(numbers, target - numbers[i], i + 1, len(numbers) - 1)
            # print(pos, numbers[i], target - numbers[i])
            if pos != -1:
                return [i + 1, pos + 1]
        
        


    def binSearch(self, numbers, target, lo, hi):    
        while lo <= hi: 
            mid = (hi + lo) // 2  
            if numbers[mid] == target: 
                return mid
            elif numbers[mid] > target: 
                hi = mid - 1
            elif numbers[mid] < target:
                lo = mid + 1
        return -1