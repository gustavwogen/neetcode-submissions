class Solution:
    def solve(self, board: List[List[str]]) -> None:
        def bfs(row, col):
            queue = deque([(row, col)])
            seen = {(row, col)}
            dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            while queue:
                row, col = queue.popleft()
                board[row][col] = "A"
                for dr, dc in dirs:
                    new_row, new_col = row + dr, col + dc
                    if (
                        new_row < 0
                        or new_row >= len(board)
                        or new_col < 0
                        or new_col >= len(board[0])
                        or (new_row, new_col) in seen
                        or board[new_row][new_col] != "O"
                    ):
                        continue
                    seen.add((new_row, new_col))
                    queue.append((new_row, new_col))

        for row in range(len(board)):
            if board[row][0] == "O":
                bfs(row, 0)
            if board[row][len(board[0]) - 1] == "O":
                bfs(row, len(board[0]) - 1)

        for col in range(len(board[0])):
            if board[0][col] == "O":
                bfs(0, col)
            if board[len(board) - 1][col] == "O":
                bfs(len(board) - 1, col)

        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] == "A":
                    board[row][col] = "O"
                elif board[row][col] == "O":
                    board[row][col] = "X"