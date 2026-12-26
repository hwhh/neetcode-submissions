class Solution:
    def isValid(self, s: str) -> bool:
        
       
        i = 0
        stack = []
        
        m = {
            '{' : '}',
            '[' : ']',
            '(' : ')'
        }

        while i < len(s): 
            if s[i] in m.keys(): 
                stack.append(s[i])
            else: 
                if not len(stack) or s[i] != m[stack[-1]]:
                    return False
                
                stack.pop()
            i += 1
        return len(stack) == 0