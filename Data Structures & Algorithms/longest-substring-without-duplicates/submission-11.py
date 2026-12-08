class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0
        substr = set()
        output = 0

        for right in range(len(s)):
            while s[right] in substr:
                substr.remove(s[left])
                left += 1
            substr.add(s[right])
            output = max(output, right - left + 1)

        return output
        