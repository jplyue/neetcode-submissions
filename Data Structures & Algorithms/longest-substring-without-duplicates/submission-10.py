class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        substr = set()
        length = len(s)
        output = 0
        left = 0
        right = 0

        for right in range(length):
            while s[right] in substr:
                substr.remove(s[left])
                left += 1
            substr.add(s[right])
            output = max(output, right -left + 1)
        
        return output