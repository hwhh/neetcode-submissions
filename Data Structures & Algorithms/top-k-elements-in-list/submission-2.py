class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        d = {}
        for n in nums: 
            d[n] = d.get(n, 0) + 1
    
        v = sorted([[k, v] for k, v in d.items()], key=lambda x: -x[1])
        return [x[0] for x in v[:k]]