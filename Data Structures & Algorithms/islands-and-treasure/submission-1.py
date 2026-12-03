class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        land_cells = deque()
        seen = set()
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 0:
                    land_cells.append((row, col))
                    seen.add((row, col))

        while land_cells:
            row, col = land_cells.popleft()
            distance = grid[row][col]
            for dr, dc in dirs:
                new_row, new_col = row + dr, col + dc
                if (
                    new_row < 0
                    or new_row >= len(grid)
                    or new_col < 0
                    or new_col >= len(grid[0])
                ):
                    continue
                elif (new_row, new_col) in seen:
                    continue
                elif grid[new_row][new_col] == -1:
                    continue
                new_distance = distance + 1
                grid[new_row][new_col] = new_distance
                land_cells.append((new_row, new_col))
                seen.add((new_row, new_col))