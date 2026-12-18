class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # store dict for each char, char:#times
        char_dict = {}

        for char in s:
            char_dict[char] = char_dict.get(char, 0) + 1

        for char in t:
            char_dict[char] = char_dict.get(char, 0) - 1    

        for char in char_dict:
            if char_dict[char] != 0:
                return False
        
        return True