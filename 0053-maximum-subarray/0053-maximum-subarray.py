class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        _max = res = nums[0]

        for i in range(1, len(nums)):
            if nums[i] > _max+nums[i]:
                _max = nums[i]
            else:
                _max += nums[i]
            
            res = max(res, _max)
        return res