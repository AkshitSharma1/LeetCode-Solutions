class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        @cache
        def f(day,hold):
            if day==len(prices): return 0
            if hold:
                return max(prices[day] + f(day+1,False),f(day+1,True))
            else:
                return max(-prices[day] + f(day,True),0 + f(day+1,False))
        return f(0,0)
        
        