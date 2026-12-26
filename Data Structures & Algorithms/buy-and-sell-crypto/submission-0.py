class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cost, best = prices[0], 0
        for i in range(1, len(prices)):
            best = max(prices[i] - cost, best)
            cost = min(prices[i], cost)
        return best

            