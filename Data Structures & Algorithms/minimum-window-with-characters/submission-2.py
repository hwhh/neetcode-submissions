from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""

        t_count = Counter(t)
        diff_count = len(t)
        lo, hi = 0, 0
        best = ""

        while hi < len(s):

            # Expand the window
            while diff_count > 0 and hi < len(s):
                if s[hi] in t_count:
                    if t_count[s[hi]] > 0:
                        diff_count -= 1

                    t_count[s[hi]] -= 1

                hi += 1

            # Shrink the window
            while diff_count == 0:
                if not best or hi - lo < len(best):
                    best = s[lo:hi]

                if s[lo] in t_count:
                    t_count[s[lo]] += 1

                    if t_count[s[lo]] > 0:
                        diff_count += 1

                lo += 1

        return best
                

            
            
            



                    
        



