class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [(temperatures[-1], len(temperatures) - 1)]
        res = [None] * len(temperatures)
        res[-1] = 0
        for i in range(len(temperatures) - 2, -1, -1):
            prev_temp = temperatures[i + 1]
            if temperatures[i] < prev_temp:
                stack.append((prev_temp, i + 1))
                res[i] = 1
            elif temperatures[i] >= prev_temp:
                while stack and temperatures[i] >= stack[-1][0]:
                    stack.pop()
                if not stack:
                    stack.append((temperatures[i], i))
                    res[i] = 0
                    continue
                top_temp, top_index = stack[-1]
                res[i] = top_index - i

        return res