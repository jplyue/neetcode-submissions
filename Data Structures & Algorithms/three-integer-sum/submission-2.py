class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        s_nums = sorted(nums)
        res = set()

        for i in range(n-2):
            l = i+1
            r = n-1
            while l < r:
                pair_sum = s_nums[l] + s_nums[r]

                if pair_sum > -s_nums[i]:
                    r -= 1

                elif pair_sum < -s_nums[i]:
                    l += 1
                
                else:
                    res.add((s_nums[i], s_nums[l], s_nums[r]))
                    l += 1
                    r -= 1

        return [list(item) for item in res]