class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # brute force
        length = len(nums)
        res = set()

        for m in range(length):
            seen = set()
            for n in range(m+1, length):
                target = - nums[m] - nums[n]
                
                if target in seen:
                    res.add(tuple(sorted([nums[m], nums[n], target])))
                    
                seen.add(nums[n])
                        
        return [list(item) for item in res]
        
