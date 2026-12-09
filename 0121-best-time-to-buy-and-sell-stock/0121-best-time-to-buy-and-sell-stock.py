class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        res = 0
        curr_min = prices[0]
        for num in prices:
            if num < curr_min:
                curr_min = num
                curr_min = min(num, curr_min)
            else:
                res = max(res, num-curr_min)
        return res
