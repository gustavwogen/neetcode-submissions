class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        table = {
            "rows": {i: set() for i in range(1, 10)},
            "cols": {i: set() for i in range(1, 10)}
        }

        for row in range(len(board)):
            for col in range(len(board[row])):
                if board[row][col].isnumeric() and (
                    board[row][col] in table["rows"][row + 1]
                    or board[row][col] in table["cols"][col + 1]
                ):
                    return False
                table["rows"][row + 1].add(board[row][col])
                table["cols"][col + 1].add(board[row][col])
                if self.check_box(board, row, col):
                    return False
        return True

    def check_box(self, board, row, col):
        box = set()
        box_r, box_c = row // 3 * 3, col // 3 * 3

        if box_r != row or box_c != col:
            return False
        for r in range(box_r, box_r + 3):
            for c in range(box_c, box_c + 3):
                if board[r][c].isnumeric():
                    if board[r][c] in box:
                        return True
                    box.add(board[r][c])