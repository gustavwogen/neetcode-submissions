class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b
        }
        stack = []
        for token in tokens:
            if token in ops:
                b, a = int(stack.pop()), int(stack.pop())
                stack.append(ops[token](a, b))
            else:
                stack.append(int(token))
        return int(stack[-1])
        