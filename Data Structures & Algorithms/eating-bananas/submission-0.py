import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        
        def is_valid(k):
            hours = sum(math.ceil(p / k) for p in piles)
            return hours <= h

        lo, hi = 1, max(piles)

        while lo < hi:
            mid = (lo + hi) // 2

            if is_valid(mid):
                hi = mid
            else:
                lo = mid + 1

        return lo
            

            


