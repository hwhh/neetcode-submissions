class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        def is_number(s):
            try:
                return math.isfinite(float(s))
            except ValueError:
                return False


        i, res = 0, 0
        stack = []
        while i < len(tokens): 
            val = tokens[i]
            
            if is_number(val): 
                stack.append(int(val))
            else: 
                a, b = stack.pop(), stack.pop()
                if val == '/':
                    stack.append(int(b / a))
                elif val == '*':
                    stack.append(b * a)
                elif val == '+':
                    stack.append(b + a)
                elif val == '-' :
                    stack.append(b - a)
                
            i += 1
        
        return stack[-1]
        