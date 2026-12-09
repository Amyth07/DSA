class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        res = 0
        curr_min = prices[0]
        for num in prices:
            curr_min = min(num, curr_min)
            res = max(res, num-curr_min)
        return res
