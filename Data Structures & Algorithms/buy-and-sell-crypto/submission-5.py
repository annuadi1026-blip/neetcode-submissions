class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price=float('inf')
        max_profit=0

        for i in range(len(prices)):
            if min_price>prices[i]:
                min_price=prices[i]
            elif max_profit<prices[i]:
                max_profit=max(prices[i]-min_price,max_profit)
        
        return max_profit
        