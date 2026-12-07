class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [10,1,5,6,7,1]
        max_profit = 0
        min_price = prices[0]
        for i in range(1, len(prices)):
            profit = prices[i] - min_price

            min_price = min(min_price, prices[i]) 

            max_profit = max(max_profit, profit) 


        return max_profit