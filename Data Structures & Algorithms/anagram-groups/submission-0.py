class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # 1. sort each item
        # 2. store into a hashmap
        # 3. compare if key exists, then append.

        mapStrs = defaultdict(list)
        
        for item in strs:
            sortedItem = ''.join(sorted(item))
            mapStrs[sortedItem].append(item)

        return list(mapStrs.values())