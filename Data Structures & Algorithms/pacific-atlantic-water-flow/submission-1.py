class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS = len(heights)
        COLS = len(heights[0])
        
        pacific = set()
        atlantic = set()
        
        def dfs(visited, r, c):
            if (r, c) in visited:
                return
            visited.add((r, c))
            dirs = [(1, 0), (-1, 0), (0, -1), (0, 1)]
            for dr, dc in dirs:
                new_r = r + dr
                new_c = c + dc
                if 0 <= new_r < ROWS and 0 <= new_c < COLS and heights[new_r][new_c] >= heights[r][c]:
                    dfs(visited, new_r, new_c)
                    
        for r in range(ROWS):
            dfs(pacific, r, 0)
            dfs(atlantic, r, COLS-1)
            
        for c in range(COLS):
            dfs(pacific, 0, c)
            dfs(atlantic, ROWS-1, c)
            
        return list(pacific.intersection(atlantic))