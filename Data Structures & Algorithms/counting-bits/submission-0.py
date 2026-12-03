class Solution:
    def countBits(self, n: int) -> List[int]:
        #1. build array from range(0, n)
        #2. convert to binary num
        #3. count 1
        result = [0] * (n+1)

        for i in range(0, n+1):
            n = i
            count1 = 0
            while n != 0:
                n = n & n-1
                count1 += 1
            result[i] = count1
        
        return result
