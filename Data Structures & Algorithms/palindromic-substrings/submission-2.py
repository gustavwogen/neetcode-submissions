class Solution:
    def countSubstrings(self, s: str) -> int:
        if not s:
            return 0
        substrings = 0
        for i in range(len(s) - 1):
            # expand i left and right
            substrings += self._expand(s, i, i)
            j = i + 1
            if s[i] == s[j]:
                substrings += self._expand(s, i, j)
        substrings += 1
        return substrings
    
    def _expand(self, s, left, right):
        count = 0
        while left >= 0 and right < len(s):
            # print(f"{left = }, {right = }")
            # print(s[left:right+1])
            if s[left] == s[right]:
                count += 1
                left -= 1
                right += 1
            else:
                break
        return count