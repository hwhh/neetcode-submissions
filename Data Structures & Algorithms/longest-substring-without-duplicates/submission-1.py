class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        char_index  = {}
        best, curr, start = 0, 0, 0
        

        for i in range(len(s)):
            
            if s[i] in char_index:
                curr = i - max(char_index[s[i]], start)
                start = max(start, char_index[s[i]])
                
            else:
                curr += 1
                

            char_index[s[i]] = i
            best = max(best, curr)

        return best 

        