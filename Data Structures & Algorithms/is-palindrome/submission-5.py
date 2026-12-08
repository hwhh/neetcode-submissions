
import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        lo, hi = 0, len(s) - 1
        while lo < hi:
            while lo < hi and not s[hi].isalnum():
                hi -= 1
            while lo < hi and not s[lo].isalnum():
                lo += 1

            if s[lo].lower() != s[hi].lower():
                return False
            
            hi -= 1
            lo += 1

        return True

            
                
            
                




