class Solution:
    def countBits(self, n: int) -> List[int]:
        # dp i = dp i/2 + i&1
        result = [0]*(n+1)

        for num in range(0, n+1):
            # result[num] = result[num//2] + num % 2
            result[num] = result[num >> 1] + (num & 1)

        return result