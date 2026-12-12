class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        res = running_sum = nums[0]
        
        for i in range(1, len(nums)):
            if nums[i] > running_sum+nums[i]:
                running_sum = nums[i]
            else:
                running_sum += nums[i]

            res = max(res, running_sum)
        return res