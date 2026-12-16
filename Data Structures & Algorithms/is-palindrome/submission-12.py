class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(s.split())
        s = "".join(c for c in s if c.isalnum())
        s = s.lower()
        left = 0
        right = len(s) - 1
        while right > left:
            if s[right] != s[left]:
                return False
            left += 1
            right -= 1
        return True        