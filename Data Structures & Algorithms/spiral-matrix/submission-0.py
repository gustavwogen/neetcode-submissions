class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        left, right = 0, len(matrix[0]) - 1
        up, down = 0, len(matrix) - 1

        elements = []
        direction = 0
        while left <= right and up <= down:
            direction = direction % 4
            print(f"{direction = }")
            if direction == 0:
                for i in range(left, right + 1):
                    elements.append(matrix[up][i])
                up += 1
                direction += 1
            elif direction == 1:
                for i in range(up, down + 1):
                    elements.append(matrix[i][right])
                right -= 1
                direction += 1
            elif direction == 2:
                for i in range(right, left - 1, -1):
                    elements.append(matrix[down][i])
                down -= 1
                direction += 1
            elif direction == 3:
                for i in range(down, up - 1, -1):
                    elements.append(matrix[i][left])
                left += 1
                direction += 1
        return elements