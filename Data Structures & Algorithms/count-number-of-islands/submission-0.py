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
        if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]):
            return
        if grid[r][c] == "0":
            return
        else:
            grid[r][c] = "0"
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for dr, dc in dirs:
            self._fill(grid, r+dr, c+dc)