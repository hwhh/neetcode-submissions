class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:        
        #  |  |
        # [1, 2], [3] 
        # lo, hi 


        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        n, m = len(nums1), len(nums2)
        half = (n + m + 1) // 2 
        lo, hi = 0, n

        while lo <= hi: 
            i = (hi + lo) // 2
            j = half - i

            left1 = nums1[i - 1] if i > 0 else float('-inf') 
            right1 = nums1[i] if i < n else float('inf') 

            left2 = nums2[j - 1] if j > 0 else float('-inf') 
            right2 = nums2[j] if j < m else float('inf') 

            if left1 > right2: 
                hi = i - 1
            elif left2 > right1:
                lo = i + 1
            else: 
                if (m + n) % 2 == 1:
                    return max(left1, left2)

                return (max(left1, left2) + min(right1, right2)) / 2
