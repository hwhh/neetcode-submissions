class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {s[0]: 1}
        lo, hi = 0, 1
        
        best = 1
        while lo < hi and hi < len(s): 
            counts[s[hi]] = counts.get(s[hi], 0) + 1            
            while hi - lo + 1 - max(counts.values()) > k:
                counts[s[lo]] -= 1
                lo += 1
            best = max(best,  hi - lo + 1)
            hi += 1
        return best




        

