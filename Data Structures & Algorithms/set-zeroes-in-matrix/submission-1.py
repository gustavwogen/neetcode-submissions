class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        def _set_none(matrix, r, c):
            for i in range(len(matrix)):
                if matrix[i][c] != 0:
                    matrix[i][c] = None
            for i in range(len(matrix[0])):
                if matrix[r][i] != 0:
                    matrix[r][i] = None
                
        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                if matrix[r][c] == 0:
                    _set_none(matrix, r, c)
        
        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                if matrix[r][c] is None:
                    matrix[r][c] = 0
        