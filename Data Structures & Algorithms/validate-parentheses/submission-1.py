class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        closures = {']': '[', '}': '{', ')': '('} 
        for i in range(len(s)): 

            if s[i] in ['(', '[', '{']: 
                stack.append(s[i])
            elif len(stack) and closures[s[i]] == stack[-1]: 
                stack.pop()
            else: 
                return False
        
        return len(stack) == 0
