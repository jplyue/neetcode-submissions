class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # 1. calculate the left in output
        # 2. go through n-1 to -1, calculate output and store suffix

        n = len(nums)
        output = [1] * n

        for i in range(1, n):
            output[i] = output[i-1] * nums[i-1]

        suffix = 1
        for i in range(n-1, -1, -1):
            #output i = left i
            #output i = left i * num i+1
            #output i = left i * suffix i+1
            output[i] *= suffix
            suffix *= nums[i]

        return output