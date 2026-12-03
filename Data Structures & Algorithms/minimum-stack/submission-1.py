class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = [float("inf")]

    def push(self, val: int) -> None:
        if val <= self.min_stack[-1]:
            self.min_stack.append(val)
        self.stack.append(val)

    def pop(self) -> None:
        top = self.top()
        if top == self.min_stack[-1]:
            self.min_stack.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
