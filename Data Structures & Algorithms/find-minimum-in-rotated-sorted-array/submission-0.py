class Solution:
    # lo  mid   hi ->  lo < mid < hi -> LHS
    # [1, 2, 3, 4]
    
    # lo  mid   hi  ->  lo < mid > hi -> RHS
    # [2, 3, 4, 1]

    # lo  mid   hi  ->  lo < mid > hi -> RHS
    # [3, 4, 1, 2]

    # lo  mid  hi   ->  lo > mid < hi -> LHS
    # [4, 1, 2, 3]

    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi: 
            mid = lo + (hi - lo) // 2
            if nums[mid] > nums[hi]: # parition is RHS
                lo = mid + 1
            else: # parition is LHS
                hi = mid
        
        return nums[lo]


        