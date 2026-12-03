from collections import deque


class Solution:

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        seen = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1 and (r, c) not in seen:
                    max_area = max(max_area, self._bfs(grid, r, c, seen))
        return max_area

    def _bfs(self, grid, row, col, seen):
        area = 0
        queue = deque([(row, col)])
        seen.add((row, col))
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while queue:
            row, col = queue.popleft()
            area += 1
            for dr, dc in dirs:
                new_row, new_col = row + dr, col + dc
                if (
                    self._is_valid(grid, new_row, new_col)
                    and (new_row, new_col) not in seen
                ):
                    seen.add((new_row, new_col))
                    queue.append((new_row, new_col))
        return area

    def _is_valid(self, grid, row, col):
        return 0 <= row < len(grid) and 0 <= col < len(grid[0]) and grid[row][col] == 1