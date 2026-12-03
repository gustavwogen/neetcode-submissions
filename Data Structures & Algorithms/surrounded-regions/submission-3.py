class Solution:
    def solve(self, board: List[List[str]]) -> None:
        def bfs(row, col):
            dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            queue = deque([(row, col)])
            seen = {(row, col)}
            while queue:
                row, col = queue.popleft()
                if row in (0, len(board)-1) or col in (0, len(board[0])-1):
                    return set()
                for dr, dc in dirs:
                    new_row, new_col = row + dr, col + dc
                    if not (0 <= new_row < len(board)) or not (0 <= new_col < len(board[0])):
                        return set()
                    if (
                        board[new_row][new_col] == "O"
                        and (new_row, new_col) not in seen
                    ):
                        seen.add((new_row, new_col))
                        queue.append((new_row, new_col))
            return seen

        for row in range(1, len(board)-1):
            for col in range(1, len(board[0])-1):
                if board[row][col] == "O":
                    nodes = bfs(row, col)
                    # print(nodes)
                    for r, c in nodes:
                        board[r][c] = "X"