class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        min = prices[0]
        r = 1
        while r < len(prices):
            print(f"this is min {min} and r {r}")
            new_profit = prices[r] - min
            print("this is profit",new_profit)
            if new_profit > profit:
                profit = new_profit
                
            if min > prices[r]:
                min = prices[r]
                print(f'new min {min}')
            
            
            
            r +=1
           
        return profit