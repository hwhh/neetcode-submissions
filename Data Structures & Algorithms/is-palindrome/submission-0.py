import re


class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        s = re.sub(r'\W+', '', s)
        while i < len(s) // 2:
            if s[i].lower() != s[(len(s) - 1) - i].lower(): 
                return False
            i += 1
        return True