from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)
        for string in strs:
            sortedstr = tuple(sorted(string))
            group[sortedstr].append(string)
        return list(group.values())