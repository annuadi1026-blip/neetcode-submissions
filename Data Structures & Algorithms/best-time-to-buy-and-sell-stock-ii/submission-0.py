class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit=0
        profit=0
        current_stock=prices[0]

        for i in range(1,len(prices)):
            if current_stock>prices[i]:
                current_stock=prices[i]
            elif current_stock<prices[i]:
                profit+=prices[i]-current_stock
                current_stock=prices[i]
        return profit 
                

        