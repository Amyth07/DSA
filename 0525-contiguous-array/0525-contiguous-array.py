class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        hsh = {0: -1}
        ones = 0
        zeros = 0
        res = 0

        for idx, num in enumerate(nums):
            if num == 1:
                ones += 1
            elif num == 0:
                zeros += 1

            diff = ones - zeros
            if diff in hsh:
                res = max(res, idx-hsh[diff])
            
            else:
                hsh[diff] = idx

        return res


            
  

            

