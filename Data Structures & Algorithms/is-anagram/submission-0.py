class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        chars = [0] * 26 
        for c in s: 
            chars[ord(c) - 97] = chars[ord(c) - 97] + 1
        
        for c in t: 
            chars[ord(c) - 97] = chars[ord(c) - 97] - 1

        return all(x == 0 for x in chars)
