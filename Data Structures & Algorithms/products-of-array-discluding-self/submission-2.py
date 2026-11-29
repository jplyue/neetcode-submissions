class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # 1. left
        # 2. right
        # 3. output
        n = len(nums)
        output = [1] * n
        right = [1] * n
        leftPrefix = 1


        # left 0, no
        #      1, num 0
        #      2, num 0, 1
        #      3, num 0, 1, 2
        for i in range(1, n):
            output[i] = output[i-1] * nums[i-1]  
        
        # right 0, nums 1 2 3
        #       1, nums 2 3
        #       2, nums 3
        #       3, 
        #for i in range(n-2, -1, -1):
        #    right[i] = right[i+1] * nums[i+1]

        #for i in range(n):
        #    leftPrefix = output[i]
        #    output[i] = leftPrefix * right[i]  

        suffix = 1
        for i in range(n-1, -1, -1):
            #output n-1 output n-1
            #output n-2 output n-2, suffix n-1
            #output n-3 output n-3, suffix n-2, n-1
            output[i] *= suffix
            suffix *= nums[i]



        return output