class Solution:
    def isHappy(self, n: int) -> bool:
        sum_squares = 0
        seen = set()
        while n not in seen:
            seen.add(n)
            while n:
                digit = n % 10
                sum_squares += digit ** 2
                n //= 10
            if sum_squares == 1:
                return True
            n = sum_squares
            sum_squares = 0

        return False
        
        