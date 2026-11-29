class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n
        mulLeftToRight = [1] * n
        mulRightToLeft = [1] * n

        # multipleLeftToRight
        # mulRightToLeft
        #for i in range(0, n):

        # output[0] = mulRightToLeft[i-1]
        # output[1] = multipleLeftToRight[i-1] * mulRightToLeft[n-2-i]
        #         2                        1                     0
        #         3                        2                     -1
        #         0                        -1                    3
        #         1                        0                     2
        
        for i in range(0, n):
            mulLeftToRight[i] =  mulLeftToRight[i-1] * nums[i]

        for i in range(0, n):
            mulRightToLeft[i] =  mulRightToLeft[i-1] * nums[n-i-1]
        
        for i in range(0, n):
            if i == 0:
                output[i] = mulRightToLeft[n-2]
            elif i == n-1:
                output[i] = mulLeftToRight[n-2]
            else:
                output[i] = mulLeftToRight[i-1] * mulRightToLeft[n-2-i]

        return output