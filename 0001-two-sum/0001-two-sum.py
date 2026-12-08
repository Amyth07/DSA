class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for idx, num in enumerate(nums):
            diff = target-num

            if diff in seen:
                return [seen[diff], idx]
            
            seen[num] = idx
        
        return -1