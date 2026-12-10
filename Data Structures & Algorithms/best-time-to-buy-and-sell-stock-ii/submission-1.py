class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        

        buy = prices[0]
        total = 0
        for i in range(1, len(prices) - 1):
            if prices[i] > prices[i + 1] and prices[i] > buy:
                total += prices[i] - buy
                buy = float('inf')
        
            elif prices[i] < buy:
                buy = prices[i]
        if prices[-1] > buy:
            total += prices[-1] - buy
        return total