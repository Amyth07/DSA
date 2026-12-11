class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        if not nums:
            return [-1,-1]
        l, r = 0 , len(nums)-1
        while l < r:
            mid = l + (r-l) // 2

            if nums[mid] >= target:
                r = mid
            else:
                l = mid + 1

        leftbound = l if nums[l] == target else -1
        print(leftbound) 

        l, r = 0 , len(nums)-1
        while l < r:
            mid = l + (r-l+1) // 2

            if nums[mid] <= target:
                l = mid
            else:
                r = mid - 1

        rightbound = l if nums[l] == target else -1 

        return [leftbound, rightbound]
