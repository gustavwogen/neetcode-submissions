class StockSpanner:

    def __init__(self):
        self.stack = [] # (price, days)

    def next(self, price: int) -> int:
        cur_days = 1
        while self.stack and price >= self.stack[-1][0]:
            _, days = self.stack.pop()
            cur_days += days
        self.stack.append((price, cur_days))
        return cur_days


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)