class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        if n == 2:
            return 2
        s1 = 1
        s2 = 2
        for i in range(n-2):
            s1, s2 = s2, s1 + s2
        return s2