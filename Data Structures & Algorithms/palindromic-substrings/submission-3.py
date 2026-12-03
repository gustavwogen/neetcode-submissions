class Solution:
    def countSubstrings(self, s: str) -> int:
        substrings = 0
        for i in range(len(s)):
            substrings += self._expand(s, i, i)
            substrings += self._expand(s, i, i+1)
        return substrings
    
    def _expand(self, s, left, right):
        count = 0
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
        return count