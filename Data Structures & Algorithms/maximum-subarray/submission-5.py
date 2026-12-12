class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        r = 0
        n = len(nums)
        s = nums[0]
        res = s

        while r < n:
            if s < 0:
                r = r + 1
                s = 0
            else:
                r += 1

            if r < n:
                s += nums[r]
                res = max(res, s)

        return res
