class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        res = set()

        for i in range(n-2):
            l = i + 1
            r = n - 1

            while l < r:
                pair_sum = nums[l] + nums[r]

                if pair_sum < -nums[i]:
                    l += 1
                elif pair_sum  > -nums[i]:
                    r -= 1
                else:
                    res.add((nums[i], nums[l], nums[r]))
                    l += 1
                    r -= 1
        
        return [list(item) for item in res]