class Solution:
    # [???,???]
    def encode(self, strs: List[str]) -> str:
        result = '';
        for s in strs:
            result += str(len(s)) + '#' + s
        return result


    # [3#???6#??????100#???]
    def decode(self, s: str) -> List[str]:
        i = 0
        result = []
        print(s)
    
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            #length = int(s[j-1])
            print(i,j, s[i:j])
            length = int(s[i:j])
            result.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length

        return result