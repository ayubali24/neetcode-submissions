class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        prevMin = float('inf')
        maxProfit = 0

        for price in prices:
            maxProfit = max(maxProfit, price - prevMin)
            prevMin = min(prevMin, price)
        
        return maxProfit