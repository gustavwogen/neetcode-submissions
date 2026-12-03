class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS = len(heights)
        COLS = len(heights[0])
        
        pacific = set()
        atlantic = set()
        
        for c in range(COLS):
            pacific.add((0, c))
            atlantic.add((ROWS-1, c))
        
        for i in range(ROWS):
            pacific.add((i, 0))
            atlantic.add((i, COLS-1))
            
        # print(f"{pacific = }")
        # print(f"{atlantic = }")
        
        def find_higher(visited, r, c, prev_height):
            if r < 0 or r == ROWS or c < 0 or c == COLS or heights[r][c] < prev_height:
                return
            visited.add((r, c))
            dirs = [(1, 0), (-1, 0), (0, -1), (0, 1)]
            for dr, dc in dirs:
                if (r+dr, c+dc) not in visited:
                    find_higher(visited, r+dr, c+dc, heights[r][c])
                    
        pacific_list = list(pacific)
        for r, c in pacific_list:
            find_higher(pacific, r, c, heights[r][c])
            
        atlantic_list = list(atlantic)
        for r, c in atlantic_list:
            find_higher(atlantic, r, c, heights[r][c])
            
        # print(f"{pacific = }")
        # print(f"{atlantic = }")
        
        # find cells that can flow to pacific
        
        # find cells that can flow to atlantic
        
        # find intersection between pacific set and atlantic set
        return list(pacific.intersection(atlantic))
