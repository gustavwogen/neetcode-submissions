class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for i in range(len(temperatures)):
            temp = temperatures[i]
            while stack and temp > stack[-1][0]:
                prev_temp, prev_index = stack.pop()
                res[prev_index] = i - prev_index
            stack.append((temp, i))

        return res