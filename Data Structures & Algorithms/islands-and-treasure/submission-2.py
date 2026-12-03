class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        INF = 2147483647
        land_cells = deque()
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    land_cells.append((row, col))

        while land_cells:
            row, col = land_cells.popleft()
            distance = grid[row][col]
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                new_row, new_col = row + dr, col + dc
                if (0 <= new_row < rows and 0 <= new_col < cols and grid[new_row][new_col] == INF):
                    grid[new_row][new_col] = grid[row][col] + 1
                    land_cells.append((new_row, new_col))