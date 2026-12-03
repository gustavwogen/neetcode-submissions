class Solution:
    def countBits(self, n: int) -> List[int]:
        if n == 0:
            return [0]
        exponent = 0
        count = 1
        table = {0:0}
        res = [0]
        for i in range(1, n + 1):
            # print(f"exponent: {exponent}")
            if i == 2**exponent:
                table[i] = 1
                res.append(1)
                exponent += 1
                count = 1
            else:
                # print(2**exponent)
                table[i] = table[2**(exponent-1)] + table[count]
                res.append(table[i])
                count += 1
        return res