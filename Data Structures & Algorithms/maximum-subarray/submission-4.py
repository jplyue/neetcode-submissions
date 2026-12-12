class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # sliding window
        # start from left pointer, r = l+1, calculate sum=nums[l]
        # if sum < 0, l = r, r++, sum += nums[l]
        # else sum > 0, r ++ 

        l = 0
        r = 0
        n = len(nums)
        s = nums[0]
        res = s

        while r < n:
            if s < 0:
                l = r + 1
                r = l
                s = 0
            else:
                r += 1

            if r < n:
                s += nums[r]
                print('s',s)
                res = max(res, s)

        return res
