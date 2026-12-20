class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word = {}
        another = {}
        for c in s:
            word[c] = word.get(c, 0) + 1
        c = 0
        for c in t:
            another[c] = another.get(c, 0) + 1
        if word == another:
            return True
        else:
            return False

        
