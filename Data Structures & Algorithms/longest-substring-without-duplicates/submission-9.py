class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        substr = ""
        length = len(s)
        output = 0
        index = 0

        while index < length:
            if s[index] not in substr:
                substr += s[index]
                output = max(output, len(substr))
                index += 1
            else:
                substr = substr[substr.index(s[index])+1:]

        return output