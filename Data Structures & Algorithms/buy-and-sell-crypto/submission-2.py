class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxProf = 0
        prevMin = prices[0]

        for i in range(1, len(prices)):
            profit = prices[i] - prevMin
            maxProf = max(maxProf, profit)
            prevMin = min(prevMin, prices[i])
        
        return maxProf