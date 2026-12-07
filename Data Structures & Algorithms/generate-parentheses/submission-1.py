class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []
        def recurse(n, curr, no_open, no_close):
            # print(curr, no_open, no_close)
            if no_open == no_close == n: 
                res.append(curr)
            else:
                if no_open < n:
                    recurse(n, curr + '(', no_open + 1, no_close)
                if no_close < no_open and no_close < n: 
                    recurse(n, curr + ')', no_open, no_close + 1)
                
        
        recurse(n, '', 0, 0)
        return res