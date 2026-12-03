class Solution:
    def isPalindrome(self, s: str) -> bool:
        p1, p2 = 0, len(s)-1
        while p1 < p2:
            if s[p1].isalnum() and s[p2].isalnum():
                if s[p1].lower() != s[p2].lower():
                    return False
                p1 += 1
                p2 -= 1
            elif s[p1].isalpha():
                p2 -= 1
            else:
                p1 += 1
        return True
