class Solution:

    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res, stack = [0] * len(temperatures), []
        i = len(temperatures) - 1
        while i >= 0:
            while len(stack) and stack[-1][0] <= temperatures[i]:
                stack.pop()
            if len(stack):
                res[i] = stack[-1][1] - i
            else:
                res[i] = 0
            stack.append((temperatures[i], i))
            i -= 1
        return res


                    
                