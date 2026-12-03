class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        cols = [False] * len(matrix[0])
        rows = [False] * len(matrix)

        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                if matrix[r][c] == 0:
                    rows[r] = True
                    cols[c] = True
        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                if cols[c] or rows[r]:
                    matrix[r][c] = 0
        