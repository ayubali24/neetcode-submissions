class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        if n <= 1:
            return 0

        prevMin = prices[0]
        maxProfit = 0

        for i in range(1, n):
            maxProfit = max(maxProfit, prices[i]-prevMin)
            prevMin = min(prevMin, prices[i])

        return maxProfit
            