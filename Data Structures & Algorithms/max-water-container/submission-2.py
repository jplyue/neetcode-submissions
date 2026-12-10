class Solution:
    def maxArea(self, heights: List[int]) -> int:
        output = 0
        n = len(heights)
        l = 0 
        r = n - 1

        while l < r:
            container = (r-l) * min(heights[l], heights[r])
            output = max(output, container)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return output
        