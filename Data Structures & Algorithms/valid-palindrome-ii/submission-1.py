class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        skipped = False
        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                return self._is_palindrome(s, left + 1, right) or self._is_palindrome(
                    s, left, right - 1
                )
        return True

    def _is_palindrome(self, s, left, right):
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True