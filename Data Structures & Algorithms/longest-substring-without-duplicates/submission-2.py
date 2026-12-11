class Solution:
    
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_index = {}
        best, start = 0, 0

        for i in range(len(s)):
            if s[i] in char_index:
                start = max(start, char_index[s[i]] + 1)

            char_index[s[i]] = i
            best = max(best, i - start + 1)

        return best
            