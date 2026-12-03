class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return
        
        def bfs(row, col):
            if board[row][col] != "O":
                return
            board[row][col] = "A"
            queue = deque([(row, col)])
            dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            while queue:
                row, col = queue.popleft()
                for dr, dc in dirs:
                    new_row, new_col = row + dr, col + dc
                    if (
                        new_row < 0
                        or new_row >= len(board)
                        or new_col < 0
                        or new_col >= len(board[0])
                        or board[new_row][new_col] != "O"
                    ):
                        continue
                    board[new_row][new_col] = "A"
                    queue.append((new_row, new_col))

        rows, cols = len(board), len(board[0])
        
        for row in range(rows):
            bfs(row, 0)
            bfs(row, cols-1)

        for col in range(1, cols-1):
            bfs(0, col)
            bfs(rows-1, col)

        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] == "A":
                    board[row][col] = "O"
                elif board[row][col] == "O":
                    board[row][col] = "X"