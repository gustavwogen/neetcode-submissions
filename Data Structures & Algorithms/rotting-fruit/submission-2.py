class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minutes = 0
        fresh = 0
        rotten_fruits = deque()
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == 2:
                    rotten_fruits.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while fresh > 0 and rotten_fruits:
            fruits = len(rotten_fruits)
            print(rotten_fruits)
            for _ in range(fruits):
                r, c = rotten_fruits.popleft()
                for dir_r, dir_c in directions:
                    row, col = r + dir_r, c + dir_c
                    if row in range(len(grid)) and col in range(len(grid[0])) and grid[row][col] == 1:
                        grid[row][col] = 2
                        rotten_fruits.append((row, col))
                        fresh -= 1
                        
            minutes += 1
            
        return minutes if fresh == 0 else -1