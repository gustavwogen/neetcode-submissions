class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        found = False
        def search(word_index, r, c, visited):
            if r < 0 or r >= len(board) or c < 0 or c >= len(board[0]) or (r, c) in visited or board[r][c] != word[word_index]:
                return
            if word_index == len(word)-1:
                nonlocal found
                found = True
                return
            dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for dr, dc in dirs:
                visited.add((r, c))
                search(word_index+1, r+dr, c+dc, visited)
                visited.remove((r, c))
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == word[0]:
                    search(0, r, c, set())

        return found
        