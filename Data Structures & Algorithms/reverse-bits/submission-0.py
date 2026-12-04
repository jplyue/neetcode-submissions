class Solution:
    def reverseBits(self, n: int) -> int:
        # 1. read from last digit
        # 2. convert to 10th
        str_n = str(bin(n)[2:])
        length = len(str_n)
        reverse_str = str_n[::-1] + ("0" * (32 - length))
        
        base10 = int(reverse_str, 2)

        return base10
