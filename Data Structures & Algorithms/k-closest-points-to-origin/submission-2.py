from math import sqrt
import random

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        def dist(point):
            return point[0]**2 + point[1]**2


        def partition(lo, hi):
            r = random.randint(lo, hi)
            points[r], points[hi] = points[hi], points[r]

            pivot = dist(points[hi])
            p = lo

            for i in range(lo, hi):
                if dist(points[i]) < pivot:
                    points[p], points[i] = points[i], points[p]  
                    p += 1
                    
            points[p], points[hi] = points[hi], points[p]
            return p 
        


        lo, hi = 0, len(points) - 1
        while lo < hi:
            p = partition(lo, hi)

            if p == k - 1:
                break
            elif p < k - 1:
                lo = p + 1
            else:
                hi = p - 1
        return points[:k]

