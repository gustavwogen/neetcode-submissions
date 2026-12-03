class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        def bfs(row, col):
            dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            queue = deque([(row, col, 1)])
            seen = {(row, col)}
            while queue:
                row, col, distance = queue.popleft()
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
                    elif grid[new_row][new_col] in (-1, 0):
                        continue
                    
                    if distance < grid[new_row][new_col]:
                        grid[new_row][new_col] = distance
                        queue.append((new_row, new_col, distance+1))

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 0:
                    bfs(row, col)