class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        results = [0] * len(temperatures)
        stack = [(temperatures[-1], len(temperatures) - 1)]
        for i in range(len(temperatures) - 2, -1, -1):
            val = temperatures[i]
            while len(stack) and val >= stack[-1][0]: 
                stack.pop()
            results[i] = 0 if len(stack) == 0 else (stack[-1][1] - i)
            stack.append((val, i))
        return results