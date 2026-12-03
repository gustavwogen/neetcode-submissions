class Solution:
    def isHappy(self, n: int) -> bool:
        slow, fast = n, self.sum_squares(n)
        while slow != fast:
            fast = self.sum_squares(self.sum_squares(fast))
            slow = self.sum_squares(slow)

        return True if fast == 1 else False


    def sum_squares(self, n: int):
        s = 0
        while n:
            s += (n % 10) ** 2
            n //= 10
        return s
        
        