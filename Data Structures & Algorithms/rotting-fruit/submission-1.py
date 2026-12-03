class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minutes = -1
        rotten_fruits = []
        level = []
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == 2:
                    level.append((r, c))
        rotten_fruits.append(level)
        
        while rotten_fruits:
            new_fruits = rotten_fruits.pop()
            next_level = []
            for fruit in new_fruits:
                r, c = fruit
                neighbors = self.get_neighbors(grid, r, c)
                for neighbor in neighbors:
                    neigh_r, neigh_c = neighbor
                    grid[neigh_r][neigh_c] = 2
                    next_level.append((neigh_r, neigh_c))
            if next_level:
                rotten_fruits.append(next_level)
            minutes += 1

        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == 1:
                    return -1
        return minutes

    def get_neighbors(self, grid, r, c):
        neighbors = []
        if c > 0 and grid[r][c-1] == 1:
            neighbors.append((r, c-1))
        if c < len(grid[0])-1 and grid[r][c+1] == 1:
            neighbors.append((r, c+1))
        if r > 0 and grid[r-1][c] == 1:
            neighbors.append((r-1, c))
        if r < len(grid)-1 and grid[r+1][c] == 1:
            neighbors.append((r+1, c))
        return neighbors