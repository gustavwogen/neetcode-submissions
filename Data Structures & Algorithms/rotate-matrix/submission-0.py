class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        for r in range(len(matrix)-1):
            for c in range(1+r, len(matrix[0])):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
                
        for i in range(len(matrix)):
            matrix[i] = matrix[i][::-1]