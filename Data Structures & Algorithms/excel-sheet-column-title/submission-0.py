class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        letter_map = {i: chr(i + 65) for i in range(26)}
        ans = []
        while columnNumber:
            columnNumber -= 1
            n = columnNumber % 26
            ans.append(letter_map[n])
            columnNumber //= 26
        return "".join(reversed(ans))