class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]

        maxProfit = 0

        for p in prices:
            buy = min(buy, p)
            maxProfit = max(maxProfit, p-buy)

        return maxProfit