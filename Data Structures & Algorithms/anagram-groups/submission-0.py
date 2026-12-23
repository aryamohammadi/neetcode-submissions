from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groupanagram = defaultdict(list)
        for string in strs:
            sortstr = tuple(sorted(string))
            groupanagram[sortstr].append(string)
        return list(groupanagram.values())

