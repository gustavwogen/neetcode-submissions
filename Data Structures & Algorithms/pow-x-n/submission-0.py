class Solution:
    def myPow(self, x: float, n: int) -> float:
        ans = 1
        for i in range(abs(n)):
            ans *= x
        
        if n < 0:
            ans = 1 / ans
        return ans