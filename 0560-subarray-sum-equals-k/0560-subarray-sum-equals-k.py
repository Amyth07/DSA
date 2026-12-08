class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = {0: 1}
        running_sum = 0
        res = 0

        for num in nums:
            running_sum += num
            
            diff = running_sum - k

            if diff in seen:
                res += seen[diff]
            
            seen[running_sum] = seen.get(running_sum , 0) + 1

        return res



