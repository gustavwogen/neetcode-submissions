class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        num_islands = 0
        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    num_islands += 1
                    self._fill(grid, r, c)
        return num_islands
    
    def _fill(self, grid, r, c):
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        queue = deque([(r, c)])
        while queue:
            for i in range(len(queue)):
                cell_row, cell_col = queue.popleft()
                grid[cell_row][cell_col] = "0"
                for dr, dc in dirs:
                    if cell_row + dr < 0 or cell_row + dr == len(grid) or cell_col + dc < 0 or cell_col + dc == len(grid[0]):
                        continue
                    if grid[cell_row+dr][cell_col+dc] == "1":
                        queue.append((cell_row + dr, cell_col + dc))