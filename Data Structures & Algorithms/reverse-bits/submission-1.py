class Solution:
    def reverseBits(self, n: int) -> int:
        # read ith digit  through >> &1 get bit
        # put the bit to length-i position
        result = 0;

        for i in range(32):
            bit = n >> i & 1
            result += bit << 31 - i

        return result
